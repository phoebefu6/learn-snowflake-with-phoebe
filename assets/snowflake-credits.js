/* learn-snowflake-with-phoebe - the credits meter (browser + node).
   Follows Snowflake's documented warehouse billing, read 7 December 2026:
   - credits per hour per size (Service Consumption Table, Table 1(a) Gen1 and 1(b) Gen2, effective 3 Dec 2026);
   - per-second billing with a 60-second minimum each time a cluster starts or resumes ("Understanding compute cost");
   - a multi-cluster warehouse bills each running cluster ("multiplying the rate for the size ... and the number of
     running clusters", Consumption Table footnote 2);
   - auto-suspend only when the minimum number of clusters runs with no activity ("Multi-cluster warehouses");
   - Standard policy starts a cluster when a query queues; Economy only when there is enough load to keep it busy
     for at least 6 minutes, and marks a cluster for shutdown when it has less than 6 minutes of work left;
   - cloud services billed only above 10% of the day's warehouse credits, at 4.4 credits per hour of use.
   MODELLED (labelled on the widget): each cluster runs up to 8 queries at once (MAX_CONCURRENCY_LEVEL default 8)
   without slowing them; a query's runtime halves per size step for its parallel share only; clusters start
   instantly; Standard shuts an idle extra cluster after 120 s (the docs say "a sustained period of low load").
   Python twin: materials/credits_ref.py. Both must print the same ladder (materials/compare-canon.py). */
(function (root, factory) {
  if (typeof module === "object" && module.exports) module.exports = factory();
  else root.SnowflakeCredits = factory();
})(typeof self !== "undefined" ? self : this, function () {
  "use strict";
  var SIZES = ["XS", "S", "M", "L", "XL", "2XL", "3XL", "4XL", "5XL", "6XL"];

  function runtime(q, k) {
    var p = Math.pow(2, k);
    var num = q.work * ((1000 - q.par) * p + q.par);
    var den = 1000 * p;
    var r = Math.floor((num + den - 1) / den);
    return r < 1 ? 1 : r;
  }

  /* One warehouse over a window of `day` seconds. wh: {name,size,gen,as,min,max,policy}; qs: queries
     {id,kind,arr,after,work,par,cs} (arr -1 = released when `after` finishes). */
  function simulate(wh, qs, D, day) {
    var k = SIZES.indexOf(wh.size);
    var rate = D.rates[wh.gen || "gen1"][wh.size];
    if (k < 0 || rate === undefined || rate === null) throw new Error("no rate for " + wh.size + " " + wh.gen);
    var SLOTS = D.slots_per_cluster, SHUT = D.standard_idle_shutdown_s, ECO = D.economy_minutes_of_work_s;
    var minc = wh.min || 1, maxc = Math.max(wh.max || 1, minc), asus = wh.as;
    var byArr = {}, succ = {}, rt = {}, i, j;
    for (i = 0; i < qs.length; i++) {
      var q = qs[i];
      rt[q.id] = runtime(q, k);
      if (q.after >= 0) succ[q.after] = q.id;
      else (byArr[q.arr] = byArr[q.arr] || []).push(q.id);
    }
    for (var key in byArr) byArr[key].sort(function (a, b) { return a - b; });
    var C = [];
    for (i = 0; i < maxc; i++) C.push({ on: false, start: 0, run: [], marked: false, idleSince: 0 });
    var queue = [], suspended = true, last = 0, intervals = [];
    var busy = 0, waitAll = 0, waitMax = 0, queued = 0, firstBatch = -1, lastBatchEnd = -1, peak = 0;
    var waitKind = {}, kindOf = {}, nBi = 0;
    for (i = 0; i < qs.length; i++) { kindOf[qs[i].id] = qs[i].kind; if (qs[i].kind === "bi") nBi++; }

    function nOn() { var n = 0; for (var c = 0; c < C.length; c++) if (C[c].on) n++; return n; }
    function startCluster(c, t) { C[c].on = true; C[c].start = t; C[c].run = []; C[c].marked = false; C[c].idleSince = t; }
    function stopCluster(c, t) { intervals.push([c, C[c].start, t]); C[c].on = false; C[c].run = []; C[c].marked = false; }
    function assign(t) {
      for (var c = 0; c < C.length; c++) {
        var cl = C[c];
        if (!cl.on || cl.marked) continue;
        while (cl.run.length < SLOTS && queue.length) {
          var it = queue.shift(), id = it[1], w = t - it[0];
          cl.run.push([t + rt[id], id]);
          waitAll += w; if (w > waitMax) waitMax = w; if (w > 0) queued++;
          waitKind[kindOf[id]] = (waitKind[kindOf[id]] || 0) + w;
          if (kindOf[id] === "batch" && firstBatch < 0) firstBatch = it[0];
          last = t;
        }
      }
    }

    for (var t = 0; t < day; t++) {
      var ready = [];
      for (var c = 0; c < C.length; c++) {
        var cl = C[c];
        if (!cl.on || !cl.run.length) continue;
        var keep = [], ended = false;
        for (j = 0; j < cl.run.length; j++) {
          var e = cl.run[j];
          if (e[0] <= t) {
            ended = true;
            if (kindOf[e[1]] === "batch" && e[0] > lastBatchEnd) lastBatchEnd = e[0];
            if (succ[e[1]] !== undefined) ready.push(succ[e[1]]);
          } else keep.push(e);
        }
        cl.run = keep;
        if (ended) { last = t; if (!keep.length) cl.idleSince = t; }
      }
      if (byArr[t]) ready = ready.concat(byArr[t]);
      ready.sort(function (a, b) { return a - b; });
      for (j = 0; j < ready.length; j++) queue.push([t, ready[j]]);

      if (suspended && queue.length) {
        suspended = false;
        for (c = 0; c < minc; c++) startCluster(c, t);
        last = t;
      }
      if (!suspended) {
        assign(t);
        if (queue.length && maxc > minc) {
          var marked = -1;
          for (c = 0; c < C.length; c++) if (C[c].on && C[c].marked) { marked = c; break; }
          if (marked >= 0) { C[marked].marked = false; assign(t); }
          else if (nOn() < maxc) {
            var go;
            if (wh.policy === "ECONOMY") {
              var qw = 0;
              for (j = 0; j < queue.length; j++) qw += rt[queue[j][1]];
              go = qw >= ECO;
            } else go = true;
            if (go) {
              for (c = 0; c < C.length; c++) if (!C[c].on) { startCluster(c, t); break; }
              assign(t);
            }
          }
        }
        // scale in: one cluster per second, never below the minimum
        if (!queue.length && nOn() > minc) {
          if (wh.policy === "ECONOMY") {
            for (c = C.length - 1; c >= 0; c--) {
              var x = C[c];
              if (!x.on || x.marked) continue;
              var rem = 0;
              for (j = 0; j < x.run.length; j++) if (x.run[j][0] - t > rem) rem = x.run[j][0] - t;
              if (rem < ECO) { x.marked = true; }
              break;
            }
            for (c = C.length - 1; c >= 0; c--) {
              if (C[c].on && C[c].marked && !C[c].run.length && nOn() > minc) { stopCluster(c, t); break; }
            }
          } else {
            for (c = C.length - 1; c >= 0; c--) {
              var y = C[c];
              if (y.on && !y.run.length && t - y.idleSince >= SHUT) { stopCluster(c, t); break; }
            }
          }
        }
        // auto-suspend: minimum clusters running, nothing queued or running, idle long enough
        if (asus > 0 && !queue.length && nOn() <= minc && t - last >= asus) {
          var idle = true;
          for (c = 0; c < C.length; c++) if (C[c].on && C[c].run.length) idle = false;
          if (idle) {
            for (c = 0; c < C.length; c++) if (C[c].on) stopCluster(c, t);
            suspended = true;
          }
        }
      }
      var on = 0;
      for (c = 0; c < C.length; c++) if (C[c].on) { on++; if (C[c].run.length) busy++; }
      if (on > peak) peak = on;
    }
    for (c = 0; c < C.length; c++) if (C[c].on) stopCluster(c, day);
    intervals.sort(function (a, b) { return a[1] - b[1] || a[0] - b[0]; });
    var onS = 0;
    for (i = 0; i < intervals.length; i++) onS += intervals[i][2] - intervals[i][1];
    return { name: wh.name, size: wh.size, gen: wh.gen || "gen1", rate: rate, as: asus, min: minc, max: maxc,
             policy: wh.policy || "STANDARD", queries: qs.length, intervals: intervals, resumes: intervals.length,
             on_s: onS, busy_s: busy, wait_s: waitAll, wait_max_s: waitMax, queued: queued,
             wait_bi_s: waitKind.bi || 0, n_bi: nBi, peak_clusters: peak,
             batch_runtime_s: firstBatch >= 0 && lastBatchEnd >= 0 ? lastBatchEnd - firstBatch : null };
  }

  /* Bill one warehouse's intervals. mode: "correct" | "hourly" | "nomin" | "nocs" (nocs bills like correct). */
  function billed(sim, mode) {
    var s = 0;
    for (var i = 0; i < sim.intervals.length; i++) {
      var d = sim.intervals[i][2] - sim.intervals[i][1];
      if (mode === "hourly") s += Math.ceil(d / 3600) * 3600 || 3600;
      else if (mode === "nomin") s += d;
      else s += d < 60 ? 60 : d;
    }
    return s;
  }

  /* A plan: list of warehouses, each taking the queries whose kind it lists. */
  function runPlan(plan, D, mode, queries, day) {
    queries = queries || D.queries;
    day = day || D.day_s;
    var whs = [], whCredits = 0, busyCredits = 0, csMs = 0, waitBi = 0, nBi = 0, waitMax = 0, batch = null;
    for (var i = 0; i < plan.length; i++) {
      var wh = plan[i], qs = [];
      for (var j = 0; j < queries.length; j++) if (wh.kinds.indexOf(queries[j].kind) >= 0) qs.push(queries[j]);
      var sim = simulate(wh, qs, D, day);
      var bs = billed(sim, mode);
      var cr = bs * sim.rate / 3600;
      var bc = sim.busy_s * sim.rate / 3600;
      for (j = 0; j < qs.length; j++) csMs += qs[j].cs;
      whCredits += cr; busyCredits += bc;
      waitBi += sim.wait_bi_s; nBi += sim.n_bi; if (sim.wait_max_s > waitMax) waitMax = sim.wait_max_s;
      if (sim.batch_runtime_s !== null) batch = sim.batch_runtime_s;
      delete sim.intervals;
      sim.billed_s = bs; sim.credits = cr;
      whs.push(sim);
    }
    var csUsed = csMs * D.cloud_services_credits_per_hour / 3600000;
    var csBilled = mode === "nocs" ? csUsed : Math.max(0, csUsed - 0.1 * whCredits);
    var total = whCredits + csBilled;
    return { wh_credits: whCredits, cs_used: csUsed, cs_billed: csBilled, total: total,
             usd: total * D.price.usd_per_credit, idle_share: whCredits > 0 ? (whCredits - busyCredits) / whCredits : 0,
             wait_bi_s: waitBi, n_bi: nBi, wait_bi_avg_s: nBi ? waitBi / nBi : 0, wait_max_s: waitMax, batch_runtime_s: batch, whs: whs };
  }

  var ALL = ["load", "adhoc", "batch", "bi"];
  var RUNGS = [
    { id: "one600", label: "One XS warehouse for everything, auto-suspend 600 s (the CREATE WAREHOUSE default)",
      plan: [{ name: "QUILLBANK_WH", size: "XS", as: 600, min: 1, max: 1, policy: "STANDARD", kinds: ALL }] },
    { id: "one60", label: "Same warehouse, auto-suspend 60 s",
      plan: [{ name: "QUILLBANK_WH", size: "XS", as: 60, min: 1, max: 1, policy: "STANDARD", kinds: ALL }] },
    { id: "batchM", label: "Move the nightly batch to TRANSFORM_WH, size M",
      plan: [{ name: "QUILLBANK_WH", size: "XS", as: 60, min: 1, max: 1, policy: "STANDARD", kinds: ["load", "adhoc", "bi"] },
             { name: "TRANSFORM_WH", size: "M", as: 60, min: 1, max: 1, policy: "STANDARD", kinds: ["batch"] }] },
    { id: "biMulti", label: "Give BI its own BI_WH, size S, multi-cluster 1 to 3 (Standard)",
      plan: [{ name: "LOAD_WH", size: "XS", as: 60, min: 1, max: 1, policy: "STANDARD", kinds: ["load"] },
             { name: "TRANSFORM_WH", size: "M", as: 60, min: 1, max: 1, policy: "STANDARD", kinds: ["batch"] },
             { name: "BI_WH", size: "S", as: 60, min: 1, max: 3, policy: "STANDARD", kinds: ["bi", "adhoc"] }] },
    { id: "biEco", label: "Same, with BI_WH on the Economy scaling policy",
      plan: [{ name: "LOAD_WH", size: "XS", as: 60, min: 1, max: 1, policy: "STANDARD", kinds: ["load"] },
             { name: "TRANSFORM_WH", size: "M", as: 60, min: 1, max: 1, policy: "STANDARD", kinds: ["batch"] },
             { name: "BI_WH", size: "S", as: 60, min: 1, max: 3, policy: "ECONOMY", kinds: ["bi", "adhoc"] }] }
  ];
  var ANTI = [
    { id: "never", label: "Anti-lever: auto-suspend 0 (never) on all three",
      plan: [{ name: "LOAD_WH", size: "XS", as: 0, min: 1, max: 1, policy: "STANDARD", kinds: ["load"] },
             { name: "TRANSFORM_WH", size: "M", as: 0, min: 1, max: 1, policy: "STANDARD", kinds: ["batch"] },
             { name: "BI_WH", size: "S", as: 0, min: 1, max: 3, policy: "STANDARD", kinds: ["bi", "adhoc"] }] },
    { id: "x4", label: "Anti-lever: size TRANSFORM_WH up to 4XL for speed",
      plan: [{ name: "LOAD_WH", size: "XS", as: 60, min: 1, max: 1, policy: "STANDARD", kinds: ["load"] },
             { name: "TRANSFORM_WH", size: "4XL", as: 60, min: 1, max: 1, policy: "STANDARD", kinds: ["batch"] },
             { name: "BI_WH", size: "S", as: 60, min: 1, max: 3, policy: "STANDARD", kinds: ["bi", "adhoc"] }] }
  ];

  function ladder(D, mode) {
    return RUNGS.concat(ANTI).map(function (r) {
      var o = runPlan(r.plan, D, mode || "correct");
      o.id = r.id; o.label = r.label;
      return o;
    });
  }

  /* The batch alone on every size: runtime falls, credits climb (the 4XL anti-lever's curve). */
  function sweep(D, mode) {
    var out = [];
    for (var k = 0; k < 8; k++) {
      var o = runPlan([{ name: "TRANSFORM_WH", size: SIZES[k], as: 60, min: 1, max: 1, policy: "STANDARD", kinds: ["batch"] }], D, mode || "correct");
      out.push({ size: SIZES[k], credits: o.wh_credits, batch_runtime_s: o.batch_runtime_s });
    }
    return out;
  }

  /* Builder-session budgets: each session's small plan over a one-hour window. */
  function sessions(D) {
    var out = {};
    Object.keys(D.sessions).sort().forEach(function (sid) {
      var S = D.sessions[sid], plan = [], qs = [];
      S.whs.forEach(function (w, wi) {
        var kind = "s" + wi;
        plan.push({ name: w.name, size: w.size, as: w.as, min: 1, max: 1, policy: "STANDARD", kinds: [kind] });
        w.q.forEach(function (q) { qs.push({ id: qs.length, kind: kind, arr: q.arr, after: -1, work: q.work, par: q.par, cs: q.cs }); });
      });
      var o = runPlan(plan, D, "correct", qs, D.session_window_s);
      out[sid] = { credits: o.total, wh_credits: o.wh_credits, usd: o.usd, whs: o.whs.map(function (w) { return [w.name, w.size, w.credits]; }) };
    });
    return out;
  }

  return { SIZES: SIZES, runtime: runtime, simulate: simulate, billed: billed, runPlan: runPlan,
           RUNGS: RUNGS, ANTI: ANTI, ladder: ladder, sweep: sweep, sessions: sessions };
});
