"""Builder session 3, run locally: the sizing experiment on the course credits engine (Python twin).
The constructed nightly batch (12 dependent steps) run alone on each size, auto-suspend 60 s, Gen1 rates."""
import json, os, sys
H = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, H)
import credits_ref as C
D = json.load(open(os.path.join(H, "quillbank-day.json")))
prev = None
for s in C.sweep(D):
    note = "" if prev is None else "  runtime x%.2f, credits x%.2f vs the size below" % (s["batch_runtime_s"] / prev["batch_runtime_s"], s["credits"] / prev["credits"])
    print("%-4s runtime %5d s  credits %7.3f%s" % (s["size"], s["batch_runtime_s"], s["credits"], note))
    prev = s
