"""Compare python and node canon BY VALUE (role resolver verdicts + credits ladders, breaks, sweep, session
budgets). Exit 1 on any difference. Self-test: --plant perturbs one node number (BI_WH credits on the
multi-cluster rung) by 0.1% and must fail."""
import json, subprocess, sys, os
H = os.path.dirname(os.path.abspath(__file__))
def sh(cmd): return json.loads(subprocess.check_output(cmd, cwd=H))
r_py, r_js = sh([sys.executable, "roles_eval.py", "--json"]), sh(["node", "run-roles-node.js"])
c_py, c_js = sh([sys.executable, "credits_ref.py", "--json"]), sh(["node", "run-credits-node.js"])
if "--plant" in sys.argv:
    w = c_js["correct"][3]["whs"][2]
    w["credits"] *= 1.001
bad = []
def walk(a, b, where):
    if isinstance(a, dict):
        if set(a) != set(b): bad.append((where, "keys", sorted(set(a) ^ set(b)))); return
        for k in a: walk(a[k], b[k], where + "." + k)
    elif isinstance(a, list):
        if len(a) != len(b): bad.append((where, "len")); return
        for i, (x, y) in enumerate(zip(a, b)): walk(x, y, where + "[%d]" % i)
    elif isinstance(a, bool) or isinstance(b, bool):
        if a != b: bad.append((where, a, b))
    elif isinstance(a, (int, float)) and isinstance(b, (int, float)):
        if abs(a - b) > 1e-9: bad.append((where, a, b))
    elif a != b: bad.append((where, a, b))
walk(r_py, r_js, "roles")
walk(c_py, c_js, "credits")
print("ROLES scores", r_py["scores"], "failing", r_py["failing"], "antilever", r_py["antilever"])
for r in c_py["correct"]:
    print("CREDITS %-8s total %.3f usd %.2f idle %.3f cs_billed %.3f bi_wait_avg %.1f max %d batch %s"
          % (r["id"], r["total"], r["usd"], r["idle_share"], r["cs_billed"], r["wait_bi_avg_s"], r["wait_max_s"], r["batch_runtime_s"]))
print("SESSIONS", {k: round(v["credits"], 3) for k, v in c_py["sessions"].items()})
print("DIFFERENCES:", bad[:10] if bad else "none")
sys.exit(1 if bad else 0)
