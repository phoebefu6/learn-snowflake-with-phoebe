/* learn-snowflake-with-phoebe - the credits and roles bench (builder session 8) and the two mini widgets
   (leader sessions 2 and 3). Needs: snowflake-credits.js (SnowflakeCredits), snowflake-credits-data.js
   (SNOWFLAKE_CREDITS_DATA), snowflake-roles.js (SnowflakeRoles), snowflake-roles-data.js (SNOWFLAKE_ROLES_DATA).
   Every number is computed in this page by the same engines the Python twins (materials/credits_ref.py,
   materials/roles_eval.py) were checked against. Mounts: #sf-credits-bench, #sf-roles-bench, #sf-credits-mini,
   #sf-roles-mini. Page API: SNOWFLAKE_BENCH.setRung(id), .setBreak(mode), .setCase(n) (1-based), .setAnti(bool),
   .state for read-back. */
(function () {
  "use strict";
  var SC = window.SnowflakeCredits, CD = window.SNOWFLAKE_CREDITS_DATA, SR = window.SnowflakeRoles, RD = window.SNOWFLAKE_ROLES_DATA;
  var API = window.SNOWFLAKE_BENCH = window.SNOWFLAKE_BENCH || { state: {} };
  var RAIL = "Credits follow Snowflake's documented billing rules on a constructed workload; your account's rates depend on " +
             "edition, region and contract. Access verdicts follow Snowflake's documented role model; real accounts also have " +
             "network policies, masking and row access policies, and org-level roles.";

  function $(id) { return document.getElementById(id); }
  function esc(s) { return String(s).replace(/&/g, "&amp;").replace(/</g, "&lt;").replace(/>/g, "&gt;"); }
  function f3(x) { return Number(x).toFixed(3); }
  function usd(x) { return Number(x).toLocaleString("en-US", { minimumFractionDigits: 2, maximumFractionDigits: 2 }); }
  function pct(x) { return (100 * x).toFixed(1) + "%"; }
  function mins(s) { return s === null || s === undefined ? "-" : (s / 60).toFixed(1) + " min"; }

  var BREAKS = { hourly: "Break: bill per hour, not per second", nomin: "Break: ignore the 60 s minimum",
                 nocs: "Break: ignore the cloud services 10% rule" };
  var PRICE = CD ? CD.price : null;
  var PRICE_LINE = PRICE ? "at " + usd(PRICE.usd_per_credit) + " USD per credit (" + PRICE.edition + " edition, " + PRICE.cloud + " " +
                   PRICE.region + ", on demand, Snowflake Service Consumption Table read " + CD.retrieved + "; re-verify before delivery)" : "";

  /* ---------------- shared credits state ---------------- */
  var LAD = null;
  function ladders() {
    if (LAD) return LAD;
    LAD = {};
    ["correct", "hourly", "nomin", "nocs"].forEach(function (m) { LAD[m] = SC.ladder(CD, m); });
    LAD.sweep = SC.sweep(CD);
    LAD.sessions = SC.sessions(CD);
    return LAD;
  }
  function rungDef(id) { return SC.RUNGS.concat(SC.ANTI).filter(function (r) { return r.id === id; })[0]; }

  /* ---------------- full credits bench ---------------- */
  var cRoot = $("sf-credits-bench");
  if (cRoot && SC && CD) {
    var L = ladders();
    var cst = { rung: "one600", mode: "correct", custom: null };
    API.state.credits = cst;
    cRoot.innerHTML =
      '<div class="sf-panel">' +
      '<div class="sf-scope"><b>Constructed workload, stated:</b> one Quillbank Outfitters day of ' + CD.queries.length +
      ' queries (12 nightly batch steps from 02:00, 48 loads every 30 minutes, 60 ad hoc queries, and ' +
      CD.queries.filter(function (q) { return q.kind === "bi"; }).length + ' dashboard queries with a 09:00 to 09:45 peak), seeded and ' +
      '<b>constructed</b>, not measured. Credits per hour are Snowflake\'s published Gen1 rates; dollars are ' + PRICE_LINE + '.</div>' +
      '<h4 class="sf-h">1 · Pick a rung of the ladder</h4>' +
      '<div class="sf-tablewrap"><table class="clean sf-costs" id="sf-ladder"></table></div>' +
      '<div class="sf-two" id="sf-head"></div>' +
      '<div id="sf-whs"></div>' +
      '<h4 class="sf-h">2 · Break the billing rules on purpose</h4>' +
      '<div class="sf-row">' + Object.keys(BREAKS).map(function (m) {
        return '<button class="btn sf-break" type="button" data-mode="' + m + '">' + BREAKS[m] + '</button>'; }).join("") +
      '<span class="sf-score" id="sf-bscore"></span></div>' +
      '<h4 class="sf-h">3 · Change the selected rung yourself</h4>' +
      '<div class="sf-custom" id="sf-custom"></div>' +
      '<h4 class="sf-h">4 · The batch alone on every size: runtime flattens, credits climb</h4>' +
      '<div class="sf-tablewrap"><table class="clean sf-costs" id="sf-sweep"></table></div>' +
      '<h4 class="sf-h">5 · Builder-session budgets, computed by the same meter</h4>' +
      '<div class="sf-tablewrap"><table class="clean sf-costs" id="sf-sessions"></table></div>' +
      '<p class="sf-note"><b>Modelled, not documented:</b> each cluster runs up to 8 queries at once (the MAX_CONCURRENCY_LEVEL ' +
      'default) without slowing them; runtime halves per size step for a query\'s parallel share only; clusters start instantly; ' +
      'Standard shuts an idle extra cluster after 120 s, because the docs say only "a sustained period of low load"; suspension ' +
      'happens exactly at the auto-suspend mark, while the docs say the background check runs about every 30 seconds. ' +
      'Gen2 rates (1.35 times Gen1 on AWS) are in the custom menu; Gen2 speed gains are not modelled. ' + RAIL + '</p>' +
      '</div>';

    function current() {
      if (cst.custom) return SC.runPlan(cst.custom, CD, cst.mode);
      return L[cst.mode].filter(function (r) { return r.id === cst.rung; })[0];
    }
    function drawLadder() {
      var rows = '<tr><th>Rung</th><th>Credits</th><th>USD</th><th>Idle share</th><th>BI wait (avg / max)</th><th>Batch runtime</th></tr>';
      L[cst.mode].forEach(function (r) {
        var base = L.correct.filter(function (x) { return x.id === r.id; })[0];
        var d = r.total - base.total;
        rows += '<tr data-rung="' + r.id + '" class="' + (r.id === cst.rung && !cst.custom ? "sf-on" : "") + '"><td>' +
          (r.id === "never" || r.id === "x4" ? '<span class="sf-tag m">anti-lever</span> ' : "") + esc(r.label) +
          (cst.mode !== "correct" && Math.abs(d) > 1e-9 ? '<span class="sf-doc">' + (d > 0 ? "+" : "") + f3(d) + ' credits vs the correct rules</span>' : "") +
          '</td><td><b>' + f3(r.total) + '</b></td><td>' + usd(r.usd) + '</td><td>' + pct(r.idle_share) + '</td><td>' +
          r.wait_bi_avg_s.toFixed(1) + ' s / ' + r.wait_max_s + ' s</td><td>' + mins(r.batch_runtime_s) + '</td></tr>';
      });
      $("sf-ladder").innerHTML = rows;
      Array.prototype.forEach.call(cRoot.querySelectorAll("#sf-ladder tr[data-rung]"), function (tr) {
        tr.addEventListener("click", function () { API.setRung(tr.getAttribute("data-rung")); });
      });
    }
    function drawHead() {
      var r = current();
      API.state.credits.result = r;
      $("sf-head").innerHTML =
        '<div class="sf-big"><b id="sf-total">' + f3(r.total) + '</b><span>credits for the day</span></div>' +
        '<div class="sf-big"><b>' + usd(r.usd) + '</b><span>USD at the snapshot price</span></div>' +
        '<div class="sf-big"><b>' + pct(r.idle_share) + '</b><span>of warehouse credits billed idle</span></div>' +
        '<div class="sf-big"><b>' + r.wait_bi_avg_s.toFixed(1) + ' s</b><span>average dashboard queue wait</span></div>' +
        '<div class="sf-big"><b>' + mins(r.batch_runtime_s) + '</b><span>nightly batch runtime</span></div>';
      var h = '<div class="sf-tablewrap"><table class="clean sf-costs"><tr><th>Warehouse</th><th>Size</th><th>Auto-suspend</th><th>Clusters</th>' +
              '<th>Starts and resumes</th><th>Billed time</th><th>Credits</th></tr>';
      r.whs.forEach(function (w) {
        var on = w.busy_s / Math.max(1, w.billed_s);
        h += '<tr><td>' + esc(w.name) + '</td><td>' + w.size + (w.gen === "gen2" ? " Gen2" : "") + ' (' + w.rate + '/h)</td><td>' +
             (w.as === 0 ? "never" : w.as + " s") + '</td><td>' + w.min + (w.max > w.min ? " to " + w.max + " " + w.policy.toLowerCase() + ", peak " + w.peak_clusters : "") +
             '</td><td>' + w.resumes + '</td><td>' + mins(w.billed_s) +
             '<div class="sf-bar"><i class="run" style="width:' + (100 * on).toFixed(1) + '%"></i><i class="idle" style="width:' + (100 * (1 - on)).toFixed(1) + '%"></i></div>' +
             '</td><td><b>' + f3(w.credits) + '</b></td></tr>';
      });
      h += '</table></div><div class="sf-legend"><span><i style="background:var(--indigo)"></i>running a query</span>' +
           '<span><i style="background:var(--amber)"></i>billed while idle (auto-suspend tail and 60 s minimums)</span>' +
           '<span>Cloud services used ' + f3(r.cs_used) + ', billed ' + f3(r.cs_billed) + ' (10% of warehouse credits is ' + f3(0.1 * r.wh_credits) + ')</span></div>';
      $("sf-whs").innerHTML = h;
    }
    function drawBreakScore() {
      if (cst.mode === "correct") { $("sf-bscore").innerHTML = "Correct rules: every rung as documented."; return; }
      var n = 0, parts = [];
      L[cst.mode].forEach(function (r, i) {
        var d = r.total - L.correct[i].total;
        if (Math.abs(d) > 1e-9) { n++; parts.push(r.id + " " + (d > 0 ? "+" : "") + f3(d)); }
      });
      $("sf-bscore").innerHTML = '<b>' + n + ' of ' + L.correct.length + ' rungs change</b>' + (parts.length ? ": " + esc(parts.join(", ")) : "");
      API.state.credits.changed = n;
    }
    function drawCustom() {
      var plan = cst.custom || rungDef(cst.rung).plan;
      var h = "";
      plan.forEach(function (w, i) {
        h += '<div class="sf-row"><b>' + esc(w.name) + '</b>' +
          '<label>Size <select data-i="' + i + '" data-k="size">' + SC.SIZES.slice(0, 8).map(function (s) { return '<option' + (s === w.size ? " selected" : "") + '>' + s + '</option>'; }).join("") + '</select></label>' +
          '<label>Generation <select data-i="' + i + '" data-k="gen"><option value="gen1"' + ((w.gen || "gen1") === "gen1" ? " selected" : "") + '>Gen1</option><option value="gen2"' + (w.gen === "gen2" ? " selected" : "") + '>Gen2</option></select></label>' +
          '<label>Auto-suspend s <input type="number" min="0" step="30" value="' + w.as + '" data-i="' + i + '" data-k="as"></label>' +
          '<label>Min <input type="number" min="1" max="10" value="' + w.min + '" data-i="' + i + '" data-k="min"></label>' +
          '<label>Max <input type="number" min="1" max="10" value="' + w.max + '" data-i="' + i + '" data-k="max"></label>' +
          '<label>Policy <select data-i="' + i + '" data-k="policy"><option' + (w.policy === "STANDARD" ? " selected" : "") + '>STANDARD</option><option' + (w.policy === "ECONOMY" ? " selected" : "") + '>ECONOMY</option></select></label></div>';
      });
      h += '<div class="sf-row"><button class="btn sf-anti" type="button" id="sf-recalc">Recalculate this plan</button>' +
           '<button class="btn sf-anti" type="button" id="sf-reset">Back to the ladder rung</button><span class="sf-dim">Your plan is computed live; the ladder above stays canon.</span></div>';
      $("sf-custom").innerHTML = h;
      $("sf-recalc").addEventListener("click", function () {
        var p = JSON.parse(JSON.stringify(plan));
        Array.prototype.forEach.call($("sf-custom").querySelectorAll("[data-k]"), function (el) {
          var i = +el.getAttribute("data-i"), k = el.getAttribute("data-k"), v = el.value;
          p[i][k] = (k === "as" || k === "min" || k === "max") ? Math.max(k === "as" ? 0 : 1, parseInt(v, 10) || 0) : v;
          if (k === "size" && p[i].gen === "gen2" && !CD.rates.gen2[v]) p[i].gen = "gen1";
        });
        p.forEach(function (w) { if (w.max < w.min) w.max = w.min; });
        cst.custom = p; drawAll();
      });
      $("sf-reset").addEventListener("click", function () { cst.custom = null; drawAll(); });
    }
    function drawSweep() {
      var h = '<tr><th>TRANSFORM_WH size</th>' + L.sweep.map(function (s) { return '<th>' + s.size + '</th>'; }).join("") + '</tr>' +
              '<tr><td>Batch runtime</td>' + L.sweep.map(function (s) { return '<td>' + mins(s.batch_runtime_s) + '</td>'; }).join("") + '</tr>' +
              '<tr><td>Credits</td>' + L.sweep.map(function (s) { return '<td>' + f3(s.credits) + '</td>'; }).join("") + '</tr>';
      $("sf-sweep").innerHTML = h;
    }
    function drawSessions() {
      var h = '<tr><th>Builder session</th><th>What runs (constructed)</th><th>Warehouses</th><th>Credits</th><th>USD</th></tr>';
      Object.keys(L.sessions).forEach(function (sid) {
        var s = L.sessions[sid];
        h += '<tr><td>' + sid.replace("b", "Builder ") + '</td><td>' + esc(CD.sessions[sid].what) + '</td><td>' +
             s.whs.map(function (w) { return w[0] + " " + w[1]; }).join(", ") + '</td><td><b>' + f3(s.credits) + '</b></td><td>' + usd(s.usd) + '</td></tr>';
      });
      $("sf-sessions").innerHTML = h;
    }
    function drawAll() {
      drawLadder(); drawHead(); drawBreakScore();
      Array.prototype.forEach.call(cRoot.querySelectorAll(".sf-break"), function (b) { b.classList.toggle("is-on", b.getAttribute("data-mode") === cst.mode); });
    }
    Array.prototype.forEach.call(cRoot.querySelectorAll(".sf-break"), function (b) {
      b.addEventListener("click", function () { API.setBreak(cst.mode === b.getAttribute("data-mode") ? "correct" : b.getAttribute("data-mode")); });
    });
    API.setRung = function (id) { if (!rungDef(id)) return false; cst.rung = id; cst.custom = null; drawAll(); drawCustom(); return API.state.credits.result; };
    API.setBreak = function (m) { cst.mode = BREAKS[m] ? m : "correct"; drawAll(); return API.state.credits.changed || 0; };
    drawAll(); drawCustom(); drawSweep(); drawSessions();
  }

  /* ---------------- mini credits widget (leader session 2) ---------------- */
  var mRoot = $("sf-credits-mini");
  if (mRoot && SC && CD) {
    var ML = ladders(), pick = ["one600", "one60", "never"];
    mRoot.innerHTML = '<div class="sf-panel"><div class="sf-scope"><b>One constructed Quillbank day, one XS warehouse.</b> ' +
      'Click a setting; the credits are computed in this page with Snowflake\'s per-second billing and 60-second minimum. ' +
      'Dollars ' + PRICE_LINE + '.</div><div class="sf-row" id="sfm-btns"></div><div class="sf-two" id="sfm-head"></div>' +
      '<p class="sf-note">The full meter, with multi-cluster warehouses and three break buttons, is on the ' +
      '<a href="b8-the-credits-and-roles-bench.html#bench">credits and roles bench</a>. ' + RAIL + '</p></div>';
    var labels = { one600: "Auto-suspend 600 s (default)", one60: "Auto-suspend 60 s", never: "Never suspend (all three warehouses)" };
    $("sfm-btns").innerHTML = pick.map(function (id) { return '<button class="btn sf-break" type="button" data-r="' + id + '">' + labels[id] + '</button>'; }).join("");
    var showMini = function (id) {
      var r = ML.correct.filter(function (x) { return x.id === id; })[0];
      API.state.mini = { rung: id, total: r.total };
      $("sfm-head").innerHTML = '<div class="sf-big"><b>' + f3(r.total) + '</b><span>credits for the day</span></div>' +
        '<div class="sf-big"><b>' + usd(r.usd) + '</b><span>USD</span></div><div class="sf-big"><b>' + pct(r.idle_share) + '</b><span>billed while idle</span></div>';
      Array.prototype.forEach.call(mRoot.querySelectorAll("[data-r]"), function (b) { b.classList.toggle("is-on", b.getAttribute("data-r") === id); });
    };
    Array.prototype.forEach.call(mRoot.querySelectorAll("[data-r]"), function (b) { b.addEventListener("click", function () { showMini(b.getAttribute("data-r")); }); });
    API.setMini = showMini;
    showMini("one600");
  }

  /* ---------------- role resolver (full and mini) ---------------- */
  function rolesPanel(root, full) {
    var E = SR.make(RD), st = { idx: 2, anti: false, mode: "correct" };
    var cases = full ? RD.cases : RD.cases.filter(function (c) { return c.user === "ava" || c.user === "dee"; });
    var html = '<div class="sf-panel"><div class="sf-scope"><b>Scope, stated:</b> the <b>constructed</b> Quillbank Outfitters account ' +
      '(databases RAW, ANALYTICS, SHARED_SUPPLIERS; a managed access schema ANALYTICS.FINANCE; four warehouses; ' +
      RD.account_roles.length + ' account roles and one database role; users ava, ben, chen and dee), ' + RD.grants.length +
      ' grants and ' + RD.future.length + ' future grants. Rules read at docs.snowflake.com on ' + RD.retrieved + '.</div>' +
      '<h4 class="sf-h">' + (full ? "1 · " : "") + 'Ask as someone at Quillbank</h4>' +
      '<div class="sf-row"><label class="sf-wide">Case <select class="sfr-case"></select></label></div>' +
      '<div class="sf-verdict sfr-verdict"></div><ul class="sf-trace sfr-trace"></ul>' +
      '<div class="sf-row"><button class="btn sf-anti sfr-anti" type="button">Anti-lever: grant ACCOUNTADMIN to ava</button>' +
      '<span class="sf-count sfr-count"></span></div>';
    if (full) {
      html += '<h4 class="sf-h">2 · The test table: ' + RD.cases.length + ' cases built from Snowflake\'s documented rules</h4>' +
        '<div class="sf-row"><button class="btn sf-break" type="button" data-mode="noinherit">Break: ignore inheritance</button>' +
        '<button class="btn sf-break" type="button" data-mode="nousage">Break: skip the USAGE chain</button>' +
        '<button class="btn sf-break" type="button" data-mode="seccreate">Break: let secondary roles create objects</button>' +
        '<span class="sf-score sfr-score"></span></div>' +
        '<div class="sf-tablewrap"><table class="clean sf-cases sfr-table"></table></div>' +
        '<details class="sf-pol"><summary>The grants and future grants the resolver reads (constructed)</summary><pre class="sfr-pol"></pre></details>';
    } else {
      html += '<p class="sf-note">All ' + RD.cases.length + ' cases, three break buttons and the trace for every persona are on the ' +
        '<a href="b8-the-credits-and-roles-bench.html#bench">credits and roles bench</a>.</p>';
    }
    html += '<p class="sf-note">' + RAIL + '</p></div>';
    root.innerHTML = html;
    var q = function (c) { return root.querySelector(c); };
    var sel = q(".sfr-case");
    cases.forEach(function (c, i) {
      var o = document.createElement("option");
      o.value = i;
      o.textContent = c.id + " · " + c.user + " as " + c.primary + (c.action === "USE ROLE" ? "" : " (secondary " + c.secondary + ")") + " · " +
        c.action + " " + c.object + (c.grantee ? " to " + c.grantee : "") + (c.warehouse ? " on " + c.warehouse : "");
      sel.appendChild(o);
    });
    var A = RD.antilever, u = RD.users[A.user];
    var before = E.reach(u.roles), after = E.reach(u.roles.concat([A.role]));
    function draw() {
      var c = cases[st.idx];
      var res = E.evaluate(c, { mode: st.mode, extraRoles: st.anti && c.user === A.user ? [A.role] : null });
      var v = q(".sfr-verdict");
      v.className = "sf-verdict sfr-verdict " + (res.allow ? "is-allow" : "is-deny");
      v.innerHTML = (res.allow ? "Allowed" : "Denied") + "<span>expected " + c.expect + (res.allow === (c.expect === "allow") ? ", matches" : ", DOES NOT MATCH") + "</span>";
      q(".sfr-trace").innerHTML = res.steps.map(function (s) {
        return '<li>' + (s.ok ? "has " : "MISSING ") + esc(s.need) + (s.ok ? ": " + esc(s.path.join(" > ")) + " > " + esc(s.via) : "") + '</li>';
      }).join("") + '<li>rule: ' + esc(c.rules.map(function (r) { return RD.rules[r]; }).join("; ")) + '</li>' +
        (c.note ? '<li>note: ' + esc(c.note) + '</li>' : "");
      q(".sfr-count").innerHTML = st.anti ? "ava now reaches <b>" + after + "</b> privileges on objects, up from " + before +
        ". CREATE still uses only her primary role." : "ava reaches " + before + " privileges on objects.";
      q(".sfr-anti").classList.toggle("is-on", st.anti);
      API.state[full ? "roles" : "rolesMini"] = { "case": c.id, allow: res.allow, anti: st.anti, mode: st.mode, before: before, after: after };
      if (full) drawTable();
    }
    function drawTable() {
      var pass = 0, fails = [];
      var rows = '<tr><th>Case</th><th>Request</th><th>Expected</th><th>Resolver</th></tr>';
      RD.cases.forEach(function (c) {
        var got = E.verdict(c, { mode: st.mode });
        var ok = got === c.expect;
        if (ok) pass++; else fails.push(c.id);
        rows += '<tr class="' + (ok ? "" : "sf-fail") + '"><td>' + c.id + '</td><td>' + esc(c.user + " as " + c.primary + " · " + c.action + " " + c.object +
          (c.grantee ? " to " + c.grantee : "") + (c.warehouse ? " on " + c.warehouse : "")) + '<span class="sf-doc">' +
          esc(c.rules.map(function (r) { return RD.rules[r]; }).join("; ")) + '</span></td><td>' + c.expect + '</td><td>' + got + '</td></tr>';
      });
      q(".sfr-table").innerHTML = rows;
      var sc = q(".sfr-score");
      sc.innerHTML = '<b>' + pass + ' of ' + RD.cases.length + '</b> match' + (fails.length ? "; failing: " + fails.join(", ") : "");
      sc.classList.toggle("is-bad", fails.length > 0);
      API.state.roles.score = pass; API.state.roles.failing = fails;
      Array.prototype.forEach.call(root.querySelectorAll(".sf-break"), function (b) { b.classList.toggle("is-on", b.getAttribute("data-mode") === st.mode); });
    }
    sel.addEventListener("change", function () { st.idx = +sel.value; draw(); });
    q(".sfr-anti").addEventListener("click", function () { st.anti = !st.anti; draw(); });
    if (full) {
      q(".sfr-pol").textContent = JSON.stringify({ role_grants: RD.role_grants, grants: RD.grants, future: RD.future }, null, 1);
      Array.prototype.forEach.call(root.querySelectorAll(".sf-break"), function (b) {
        b.addEventListener("click", function () { st.mode = st.mode === b.getAttribute("data-mode") ? "correct" : b.getAttribute("data-mode"); draw(); });
      });
    }
    var startIdx = 0;
    cases.forEach(function (c, i) { if (c.id === A.case) startIdx = i; });
    st.idx = startIdx; sel.value = startIdx;
    draw();
    return {
      setCase: function (n) { var i = full ? n - 1 : n; if (i < 0 || i >= cases.length) return false; st.idx = i; sel.value = i; draw(); return API.state[full ? "roles" : "rolesMini"]; },
      setAnti: function (on) { st.anti = !!on; draw(); return API.state[full ? "roles" : "rolesMini"]; },
      setMode: function (m) { st.mode = m || "correct"; draw(); return API.state[full ? "roles" : "rolesMini"]; }
    };
  }
  if (SR && RD) {
    var rf = $("sf-roles-bench"), rm = $("sf-roles-mini");
    if (rf) { var P = rolesPanel(rf, true); API.setCase = P.setCase; API.setAnti = P.setAnti; API.setRoleBreak = P.setMode; }
    if (rm) { var PM = rolesPanel(rm, false); API.setMiniCase = PM.setCase; if (!API.setAnti) API.setAnti = PM.setAnti; }
  }
})();
