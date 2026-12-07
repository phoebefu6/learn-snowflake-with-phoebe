"""Builder session 4, run locally: check the Quillbank grants with the course resolver's Python twin before
running them in the trial. Prints the verdict for six persona requests."""
import json, os, sys
H = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, H)
import roles_eval as R
D = json.load(open(os.path.join(H, "roles-fixture.json")))
out = R.make(D)()
for cid in ["c01", "c10", "c12", "c17", "c21", "c34"]:
    c = next(x for x in D["cases"] if x["id"] == cid)
    print(cid, c["user"], "as", c["primary"], c["action"], c["object"], "->", out["verdicts"][cid], "|", c["note"] or "")
print("all cases:", out["scores"]["correct"], "of", len(D["cases"]), "match the documented rules")
