/* learn-snowflake-with-phoebe - the role and grant resolver (browser + node).
   Follows Snowflake's documented access control, read at docs.snowflake.com on 7 December 2026
   (rule ids F... point at materials/sources/access.md):
   - default deny; privileges go to roles, roles to users and to other roles (F1.3, F1.2);
   - a role inherits the privileges of every role granted to it, transitively; PUBLIC is in every role (F3.1, F2.10);
   - a schema object needs its own privilege plus USAGE or any other privilege on the database and schema (F4.1);
     a query needs USAGE on a warehouse (F4.5); the owner holds every privilege on its object (F5.1);
   - CREATE <object> is authorised by the primary role only; any other action by the primary or any active
     secondary role (F6.2, F6.3); secondary ALL = every role granted to the user (F6.6);
   - future grants reach only objects created after them; a schema-level future grant on an object type makes the
     database-level one ignored in that schema (F7.2-F7.5);
   - in a managed access schema only the schema owner or MANAGE GRANTS can grant (F8.2);
   - database roles act through the account role they are granted to, which also gets USAGE on that database,
     and cannot be activated directly (F9.2, F4.4).
   NOT modelled: network policies, masking and row access policies, org-level roles, ownership transfer,
   per-column privileges. Python twin: materials/roles_eval.py (materials/compare-canon.py checks both). */
(function (root, factory) {
  if (typeof module === "object" && module.exports) module.exports = factory();
  else root.SnowflakeRoles = factory();
})(typeof self !== "undefined" ? self : this, function () {
  "use strict";

  function make(D) {
    var OBJ = {}, i;
    D.objects.forEach(function (o) { OBJ[o.type + ":" + o.name] = o; });
    var isDbRole = {};
    D.database_roles.forEach(function (r) { isDbRole[r] = true; });
    var kids = {};
    D.role_grants.forEach(function (g) { (kids[g[1]] = kids[g[1]] || []).push(g[0]); });

    /* Effective grant table: explicit grants, ownership, future grants that apply, implicit db USAGE. */
    var EFF = [];
    D.grants.forEach(function (g) { EFF.push({ priv: g.priv, type: g.type, name: g.name, role: g.role, via: "grant" }); });
    D.objects.forEach(function (o) { EFF.push({ priv: "OWNERSHIP", type: o.type, name: o.name, role: o.owner, via: "owner" }); });
    D.objects.forEach(function (o) {
      if (o.type !== "TABLE") return;
      var parts = o.name.split("."), db = parts[0], sch = parts[0] + "." + parts[1];
      var schemaLevel = D.future.filter(function (f) { return f.type === "TABLE" && f.level === "SCHEMA" && f.container === sch && f.seq < o.seq; });
      var dbLevel = D.future.filter(function (f) { return f.type === "TABLE" && f.level === "DATABASE" && f.container === db && f.seq < o.seq; });
      var use = schemaLevel.length ? schemaLevel : dbLevel;
      use.forEach(function (f) { EFF.push({ priv: f.priv, type: "TABLE", name: o.name, role: f.role, via: "future " + f.id }); });
    });
    D.role_grants.forEach(function (g) {
      if (isDbRole[g[0]] && !isDbRole[g[1]]) EFF.push({ priv: "USAGE", type: "DATABASE", name: g[0].split(".")[0], role: g[1], via: "database role " + g[0] });
    });

    /* Roles reachable from a start set, with the parent that led to each (for the printed path). */
    function closure(start, mode) {
      var seen = {}, from = {}, order = [], q = [];
      start.forEach(function (r) { if (!seen[r]) { seen[r] = 1; from[r] = null; order.push(r); q.push(r); } });
      if (mode !== "noinherit") {
        while (q.length) {
          var r = q.shift(), ks = kids[r] || [];
          for (var j = 0; j < ks.length; j++) if (!seen[ks[j]]) { seen[ks[j]] = 1; from[ks[j]] = r; order.push(ks[j]); q.push(ks[j]); }
        }
        if (!seen.PUBLIC) { seen.PUBLIC = 1; from.PUBLIC = "(every role)"; order.push("PUBLIC"); }
      }
      return { set: seen, from: from, order: order };
    }
    function chain(cl, role) {
      var out = [role], r = role, guard = 0;
      while (cl.from[r] && cl.from[r] !== "(every role)" && guard++ < 20) { r = cl.from[r]; out.unshift(r); }
      if (cl.from[role] === "(every role)") out.unshift("(PUBLIC is in every role)");
      return out;
    }
    /* First matching grant (in EFF order) for any of privs on type:name held by a role in the closure. */
    function find(cl, privs, type, name) {
      for (var j = 0; j < EFF.length; j++) {
        var e = EFF[j];
        if (e.type === type && e.name === name && cl.set[e.role] && (privs === "ANY" || privs.indexOf(e.priv) >= 0)) return e;
      }
      return null;
    }

    function evaluate(req, opts) {
      opts = opts || {};
      var mode = opts.mode || "correct";
      var u = D.users[req.user];
      var granted = u.roles.slice();
      if (opts.extraRoles) opts.extraRoles.forEach(function (r) { if (granted.indexOf(r) < 0) granted.push(r); });
      var steps = [], allow = true, missing = null;
      function need(label, hit, cl) {
        if (hit) steps.push({ ok: true, need: label, path: [req.user].concat(chain(cl, hit.role)), via: hit.priv + " (" + hit.via + ")" });
        else { steps.push({ ok: false, need: label }); if (allow) { allow = false; missing = label; } }
      }
      if (req.action === "USE ROLE") {
        if (isDbRole[req.object]) { return { allow: false, missing: "database roles cannot be activated directly", steps: [{ ok: false, need: "activate " + req.object }] }; }
        var ucl = closure(granted, mode);
        if (ucl.set[req.object]) return { allow: true, missing: null, steps: [{ ok: true, need: "role granted to " + req.user, path: [req.user].concat(chain(ucl, req.object)), via: "role grant" }] };
        return { allow: false, missing: req.object + " is not granted to " + req.user, steps: [{ ok: false, need: "role granted to " + req.user }] };
      }
      if (granted.indexOf(req.primary) < 0) return { allow: false, missing: "primary role not granted to the user", steps: [] };
      var isCreate = req.action.indexOf("CREATE") === 0;
      var active = [req.primary];
      if (req.secondary === "ALL" && (!isCreate || mode === "seccreate")) granted.forEach(function (r) { if (active.indexOf(r) < 0) active.push(r); });
      var cl = closure(active, mode);
      var nousage = mode === "nousage";
      var o = req.object;
      if (req.action === "SELECT" || req.action === "INSERT") {
        var p = o.split("."), db = p[0], sch = p[0] + "." + p[1];
        need(req.action + " on " + o, find(cl, [req.action, "OWNERSHIP"], "TABLE", o), cl);
        if (!nousage) {
          need("USAGE (or any privilege) on database " + db, find(cl, "ANY", "DATABASE", db), cl);
          need("USAGE (or any privilege) on schema " + sch, find(cl, "ANY", "SCHEMA", sch), cl);
        }
        if (req.warehouse) need("USAGE on warehouse " + req.warehouse, find(cl, ["USAGE", "OWNERSHIP"], "WAREHOUSE", req.warehouse), cl);
      } else if (req.action === "CREATE TABLE") {
        need("CREATE TABLE on schema " + o + " (primary role)", find(cl, ["CREATE TABLE", "OWNERSHIP"], "SCHEMA", o), cl);
        if (!nousage) need("USAGE (or any privilege) on database " + o.split(".")[0], find(cl, "ANY", "DATABASE", o.split(".")[0]), cl);
      } else if (req.action === "CREATE SCHEMA") {
        need("CREATE SCHEMA on database " + o + " (primary role)", find(cl, ["CREATE SCHEMA", "OWNERSHIP"], "DATABASE", o), cl);
      } else if (req.action === "CREATE SHARE" || req.action === "CREATE DATABASE") {
        need(req.action + " on the account (primary role)", find(cl, [req.action], "ACCOUNT", o), cl);
      } else if (req.action === "GRANT SELECT") {
        var pp = o.split("."), schema = OBJ["SCHEMA:" + pp[0] + "." + pp[1]];
        var mg = find(cl, ["MANAGE GRANTS"], "ACCOUNT", "quillbank");
        if (mg) need("MANAGE GRANTS", mg, cl);
        else if (schema.managed) need("ownership of managed access schema " + schema.name, find(cl, ["OWNERSHIP"], "SCHEMA", schema.name), cl);
        else need("ownership of " + o, find(cl, ["OWNERSHIP"], "TABLE", o), cl);
      } else throw new Error("unknown action " + req.action);
      return { allow: allow, missing: missing, steps: steps, active: active };
    }

    function verdict(c, opts) { return evaluate(c, opts).allow ? "allow" : "deny"; }

    /* Distinct privilege-on-object pairs a set of granted roles reaches (secondary ALL). */
    function reach(roles) {
      var cl = closure(roles, "correct"), seen = {}, n = 0;
      EFF.forEach(function (e) { var k = e.priv + "|" + e.type + "|" + e.name; if (cl.set[e.role] && !seen[k]) { seen[k] = 1; n++; } });
      return n;
    }

    function run() {
      var out = { verdicts: {}, scores: {}, failing: {} };
      ["correct", "noinherit", "nousage", "seccreate"].forEach(function (m) {
        var pass = 0, fail = [];
        D.cases.forEach(function (c) {
          var v = verdict(c, { mode: m });
          if (m === "correct") out.verdicts[c.id] = v;
          if (v === c.expect) pass++; else fail.push(c.id);
        });
        out.scores[m] = pass; out.failing[m] = fail;
      });
      var A = D.antilever, ac = D.cases.filter(function (c) { return c.id === A.case; })[0];
      var u = D.users[A.user];
      out.antilever = { "case": A.case, before: verdict(ac), after: verdict(ac, { extraRoles: [A.role] }),
                        privs_before: reach(u.roles), privs_after: reach(u.roles.concat([A.role])), total_cases: D.cases.length,
                        cases_flipped: D.cases.filter(function (c) { return c.user === A.user && verdict(c) !== verdict(c, { extraRoles: [A.role] }); }).map(function (c) { return c.id; }) };
      out.eff_size = EFF.length;
      return out;
    }

    return { evaluate: evaluate, verdict: verdict, reach: reach, run: run, closure: closure, EFF: EFF };
  }
  return { make: make };
});
