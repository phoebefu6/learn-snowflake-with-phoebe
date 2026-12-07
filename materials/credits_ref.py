"""Python twin of assets/snowflake-credits.js (the credits meter). Same rules, same order of operations,
same data (materials/quillbank-day.json). `python3 credits_ref.py --json` prints what run-credits-node.js prints;
materials/compare-canon.py compares the two by value. Without --json it prints the canon tables.
Rules and modelling notes: see the header of assets/snowflake-credits.js."""
import json, math, os, sys

H = os.path.dirname(os.path.abspath(__file__))
SIZES = ["XS", "S", "M", "L", "XL", "2XL", "3XL", "4XL", "5XL", "6XL"]


def runtime(q, k):
    p = 2 ** k
    num = q["work"] * ((1000 - q["par"]) * p + q["par"])
    den = 1000 * p
    r = (num + den - 1) // den
    return 1 if r < 1 else r


def simulate(wh, qs, D, day):
    k = SIZES.index(wh["size"])
    rate = D["rates"][wh.get("gen", "gen1")][wh["size"]]
    SLOTS, SHUT, ECO = D["slots_per_cluster"], D["standard_idle_shutdown_s"], D["economy_minutes_of_work_s"]
    minc = wh.get("min", 1) or 1
    maxc = max(wh.get("max", 1) or 1, minc)
    asus = wh["as"]
    by_arr, succ, rt, kind_of = {}, {}, {}, {}
    n_bi = 0
    for q in qs:
        rt[q["id"]] = runtime(q, k)
        kind_of[q["id"]] = q["kind"]
        if q["kind"] == "bi":
            n_bi += 1
        if q["after"] >= 0:
            succ[q["after"]] = q["id"]
        else:
            by_arr.setdefault(q["arr"], []).append(q["id"])
    for v in by_arr.values():
        v.sort()
    C = [{"on": False, "start": 0, "run": [], "marked": False, "idle": 0} for _ in range(maxc)]
    queue, intervals = [], []
    st = {"susp": True, "last": 0, "busy": 0, "wait": 0, "wmax": 0, "queued": 0, "fb": -1, "lb": -1, "peak": 0}
    wait_kind = {}

    def n_on():
        return sum(1 for c in C if c["on"])

    def start(c, t):
        C[c].update(on=True, start=t, run=[], marked=False, idle=t)

    def stop(c, t):
        intervals.append([c, C[c]["start"], t])
        C[c].update(on=False, run=[], marked=False)

    def assign(t):
        for cl in C:
            if not cl["on"] or cl["marked"]:
                continue
            while len(cl["run"]) < SLOTS and queue:
                rdy, qid = queue.pop(0)
                w = t - rdy
                cl["run"].append([t + rt[qid], qid])
                st["wait"] += w
                st["wmax"] = max(st["wmax"], w)
                if w > 0:
                    st["queued"] += 1
                wait_kind[kind_of[qid]] = wait_kind.get(kind_of[qid], 0) + w
                if kind_of[qid] == "batch" and st["fb"] < 0:
                    st["fb"] = rdy
                st["last"] = t

    for t in range(day):
        ready = []
        for cl in C:
            if not cl["on"] or not cl["run"]:
                continue
            keep, ended = [], False
            for e in cl["run"]:
                if e[0] <= t:
                    ended = True
                    if kind_of[e[1]] == "batch" and e[0] > st["lb"]:
                        st["lb"] = e[0]
                    if e[1] in succ:
                        ready.append(succ[e[1]])
                else:
                    keep.append(e)
            cl["run"] = keep
            if ended:
                st["last"] = t
                if not keep:
                    cl["idle"] = t
        if t in by_arr:
            ready = ready + by_arr[t]
        ready.sort()
        for qid in ready:
            queue.append((t, qid))

        if st["susp"] and queue:
            st["susp"] = False
            for c in range(minc):
                start(c, t)
            st["last"] = t
        if not st["susp"]:
            assign(t)
            if queue and maxc > minc:
                marked = next((c for c in range(len(C)) if C[c]["on"] and C[c]["marked"]), -1)
                if marked >= 0:
                    C[marked]["marked"] = False
                    assign(t)
                elif n_on() < maxc:
                    if wh.get("policy") == "ECONOMY":
                        go = sum(rt[q[1]] for q in queue) >= ECO
                    else:
                        go = True
                    if go:
                        for c in range(len(C)):
                            if not C[c]["on"]:
                                start(c, t)
                                break
                        assign(t)
            if not queue and n_on() > minc:
                if wh.get("policy") == "ECONOMY":
                    for c in range(len(C) - 1, -1, -1):
                        x = C[c]
                        if not x["on"] or x["marked"]:
                            continue
                        rem = 0
                        for e in x["run"]:
                            if e[0] - t > rem:
                                rem = e[0] - t
                        if rem < ECO:
                            x["marked"] = True
                        break
                    for c in range(len(C) - 1, -1, -1):
                        if C[c]["on"] and C[c]["marked"] and not C[c]["run"] and n_on() > minc:
                            stop(c, t)
                            break
                else:
                    for c in range(len(C) - 1, -1, -1):
                        y = C[c]
                        if y["on"] and not y["run"] and t - y["idle"] >= SHUT:
                            stop(c, t)
                            break
            if asus > 0 and not queue and n_on() <= minc and t - st["last"] >= asus:
                if not any(c["on"] and c["run"] for c in C):
                    for c in range(len(C)):
                        if C[c]["on"]:
                            stop(c, t)
                    st["susp"] = True
        on = 0
        for cl in C:
            if cl["on"]:
                on += 1
                if cl["run"]:
                    st["busy"] += 1
        st["peak"] = max(st["peak"], on)
    for c in range(len(C)):
        if C[c]["on"]:
            stop(c, day)
    intervals.sort(key=lambda a: (a[1], a[0]))
    on_s = sum(b - a for _, a, b in intervals)
    return {"name": wh["name"], "size": wh["size"], "gen": wh.get("gen", "gen1"), "rate": rate, "as": asus,
            "min": minc, "max": maxc, "policy": wh.get("policy") or "STANDARD", "queries": len(qs),
            "intervals": intervals, "resumes": len(intervals), "on_s": on_s, "busy_s": st["busy"],
            "wait_s": st["wait"], "wait_max_s": st["wmax"], "queued": st["queued"],
            "wait_bi_s": wait_kind.get("bi", 0), "n_bi": n_bi, "peak_clusters": st["peak"],
            "batch_runtime_s": st["lb"] - st["fb"] if st["fb"] >= 0 and st["lb"] >= 0 else None}


def billed(sim, mode):
    s = 0
    for _, a, b in sim["intervals"]:
        d = b - a
        if mode == "hourly":
            s += (math.ceil(d / 3600) * 3600) or 3600
        elif mode == "nomin":
            s += d
        else:
            s += 60 if d < 60 else d
    return s


def run_plan(plan, D, mode, queries=None, day=None):
    queries = queries if queries is not None else D["queries"]
    day = day or D["day_s"]
    whs, wh_cr, busy_cr, cs_ms, wait_bi, n_bi, wmax, batch = [], 0, 0, 0, 0, 0, 0, None
    for wh in plan:
        qs = [q for q in queries if q["kind"] in wh["kinds"]]
        sim = simulate(wh, qs, D, day)
        bs = billed(sim, mode)
        cr = bs * sim["rate"] / 3600
        bc = sim["busy_s"] * sim["rate"] / 3600
        for q in qs:
            cs_ms += q["cs"]
        wh_cr += cr
        busy_cr += bc
        wait_bi += sim["wait_bi_s"]
        n_bi += sim["n_bi"]
        wmax = max(wmax, sim["wait_max_s"])
        if sim["batch_runtime_s"] is not None:
            batch = sim["batch_runtime_s"]
        del sim["intervals"]
        sim["billed_s"] = bs
        sim["credits"] = cr
        whs.append(sim)
    cs_used = cs_ms * D["cloud_services_credits_per_hour"] / 3600000
    cs_billed = cs_used if mode == "nocs" else max(0, cs_used - 0.1 * wh_cr)
    total = wh_cr + cs_billed
    return {"wh_credits": wh_cr, "cs_used": cs_used, "cs_billed": cs_billed, "total": total,
            "usd": total * D["price"]["usd_per_credit"],
            "idle_share": (wh_cr - busy_cr) / wh_cr if wh_cr > 0 else 0,
            "wait_bi_s": wait_bi, "n_bi": n_bi, "wait_bi_avg_s": wait_bi / n_bi if n_bi else 0,
            "wait_max_s": wmax, "batch_runtime_s": batch, "whs": whs}


ALL = ["load", "adhoc", "batch", "bi"]
def W(name, size, a, mn, mx, pol, kinds):
    return {"name": name, "size": size, "as": a, "min": mn, "max": mx, "policy": pol, "kinds": kinds}
RUNGS = [
    ("one600", "One XS warehouse for everything, auto-suspend 600 s (the CREATE WAREHOUSE default)",
     [W("QUILLBANK_WH", "XS", 600, 1, 1, "STANDARD", ALL)]),
    ("one60", "Same warehouse, auto-suspend 60 s", [W("QUILLBANK_WH", "XS", 60, 1, 1, "STANDARD", ALL)]),
    ("batchM", "Move the nightly batch to TRANSFORM_WH, size M",
     [W("QUILLBANK_WH", "XS", 60, 1, 1, "STANDARD", ["load", "adhoc", "bi"]), W("TRANSFORM_WH", "M", 60, 1, 1, "STANDARD", ["batch"])]),
    ("biMulti", "Give BI its own BI_WH, size S, multi-cluster 1 to 3 (Standard)",
     [W("LOAD_WH", "XS", 60, 1, 1, "STANDARD", ["load"]), W("TRANSFORM_WH", "M", 60, 1, 1, "STANDARD", ["batch"]),
      W("BI_WH", "S", 60, 1, 3, "STANDARD", ["bi", "adhoc"])]),
    ("biEco", "Same, with BI_WH on the Economy scaling policy",
     [W("LOAD_WH", "XS", 60, 1, 1, "STANDARD", ["load"]), W("TRANSFORM_WH", "M", 60, 1, 1, "STANDARD", ["batch"]),
      W("BI_WH", "S", 60, 1, 3, "ECONOMY", ["bi", "adhoc"])]),
    ("never", "Anti-lever: auto-suspend 0 (never) on all three",
     [W("LOAD_WH", "XS", 0, 1, 1, "STANDARD", ["load"]), W("TRANSFORM_WH", "M", 0, 1, 1, "STANDARD", ["batch"]),
      W("BI_WH", "S", 0, 1, 3, "STANDARD", ["bi", "adhoc"])]),
    ("x4", "Anti-lever: size TRANSFORM_WH up to 4XL for speed",
     [W("LOAD_WH", "XS", 60, 1, 1, "STANDARD", ["load"]), W("TRANSFORM_WH", "4XL", 60, 1, 1, "STANDARD", ["batch"]),
      W("BI_WH", "S", 60, 1, 3, "STANDARD", ["bi", "adhoc"])]),
]


def ladder(D, mode="correct"):
    out = []
    for rid, label, plan in RUNGS:
        o = run_plan(plan, D, mode)
        o["id"], o["label"] = rid, label
        out.append(o)
    return out


def sweep(D, mode="correct"):
    out = []
    for k in range(8):
        o = run_plan([W("TRANSFORM_WH", SIZES[k], 60, 1, 1, "STANDARD", ["batch"])], D, mode)
        out.append({"size": SIZES[k], "credits": o["wh_credits"], "batch_runtime_s": o["batch_runtime_s"]})
    return out


def sessions(D):
    out = {}
    for sid in sorted(D["sessions"]):
        S = D["sessions"][sid]
        plan, qs = [], []
        for wi, w in enumerate(S["whs"]):
            kind = "s%d" % wi
            plan.append(W(w["name"], w["size"], w["as"], 1, 1, "STANDARD", [kind]))
            for q in w["q"]:
                qs.append({"id": len(qs), "kind": kind, "arr": q["arr"], "after": -1, "work": q["work"], "par": q["par"], "cs": q["cs"]})
        o = run_plan(plan, D, "correct", qs, D["session_window_s"])
        out[sid] = {"credits": o["total"], "wh_credits": o["wh_credits"], "usd": o["usd"],
                    "whs": [[w["name"], w["size"], w["credits"]] for w in o["whs"]]}
    return out


def main():
    D = json.load(open(os.path.join(H, "quillbank-day.json")))
    out = {m: ladder(D, m) for m in ("correct", "hourly", "nomin", "nocs")}
    out["sweep"] = sweep(D)
    out["sessions"] = sessions(D)
    if "--json" in sys.argv:
        print(json.dumps(out, indent=1))
        return
    print("Price: %s %s %s, %.2f USD per credit (retrieved %s)" % (D["price"]["edition"], D["price"]["cloud"],
          D["price"]["region"], D["price"]["usd_per_credit"], D["retrieved"]))
    for r in out["correct"]:
        print("%-8s credits %8.3f  usd %8.2f  idle %5.1f%%  cs used %.3f billed %.3f  BI wait avg %6.1f s max %5d s  batch %s s"
              % (r["id"], r["total"], r["usd"], 100 * r["idle_share"], r["cs_used"], r["cs_billed"],
                 r["wait_bi_avg_s"], r["wait_max_s"], r["batch_runtime_s"]))
    for m in ("hourly", "nomin", "nocs"):
        ch = [(a["id"], round(b["total"] - a["total"], 3)) for a, b in zip(out["correct"], out[m]) if abs(b["total"] - a["total"]) > 1e-9]
        print("break %-6s changes %d of %d rungs: %s" % (m, len(ch), len(out["correct"]), ch))
    print("sweep", [(s["size"], round(s["credits"], 3), s["batch_runtime_s"]) for s in out["sweep"]])
    print("sessions", {k: round(v["credits"], 3) for k, v in out["sessions"].items()})


if __name__ == "__main__":
    main()
