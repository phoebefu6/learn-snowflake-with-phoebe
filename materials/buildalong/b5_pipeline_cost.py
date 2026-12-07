"""Builder session 5, run locally: what keeping a pipeline fresh costs on a user-managed XS warehouse, on the
course credits engine (Python twin). A refresh every N minutes for 24 hours, each refresh 8 s of work,
auto-suspend 60 s. Constructed; serverless tasks bill differently (multiplier 0.9 in the Consumption Table)."""
import json, os, sys
H = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, H)
import credits_ref as C
D = json.load(open(os.path.join(H, "quillbank-day.json")))
for every in (1, 5, 15, 60):
    qs = [{"id": i, "kind": "r", "arr": 30 + i * every * 60, "after": -1, "work": 8, "par": 500, "cs": 300}
          for i in range(24 * 60 // every)]
    o = C.run_plan([C.W("TRANSFORM_WH", "XS", 60, 1, 1, "STANDARD", ["r"])], D, "correct", qs, 86400)
    print("refresh every %2d min: %4d refreshes, %6.3f credits a day, %5.1f%% billed idle" % (every, len(qs), o["total"], 100 * o["idle_share"]))
