"""Python twin of assets/snowflake-roles.js (the role and grant resolver). Same rules, same evaluation order,
same fixture (materials/roles-fixture.json). `python3 roles_eval.py --json` prints what run-roles-node.js prints.
Without --json it prints the verdict table with the documented rule each case applies."""
import json, os, sys

H = os.path.dirname(os.path.abspath(__file__))


def make(D):
    OBJ = {o["type"] + ":" + o["name"]: o for o in D["objects"]}
    is_db = set(D["database_roles"])
    kids = {}
    for child, parent in D["role_grants"]:
        kids.setdefault(parent, []).append(child)
    EFF = [{"priv": g["priv"], "type": g["type"], "name": g["name"], "role": g["role"], "via": "grant"} for g in D["grants"]]
    EFF += [{"priv": "OWNERSHIP", "type": o["type"], "name": o["name"], "role": o["owner"], "via": "owner"} for o in D["objects"]]
    for o in D["objects"]:
        if o["type"] != "TABLE":
            continue
        p = o["name"].split(".")
        db, sch = p[0], p[0] + "." + p[1]
        sl = [f for f in D["future"] if f["type"] == "TABLE" and f["level"] == "SCHEMA" and f["container"] == sch and f["seq"] < o["seq"]]
        dl = [f for f in D["future"] if f["type"] == "TABLE" and f["level"] == "DATABASE" and f["container"] == db and f["seq"] < o["seq"]]
        for f in (sl if sl else dl):
            EFF.append({"priv": f["priv"], "type": "TABLE", "name": o["name"], "role": f["role"], "via": "future " + f["id"]})
    for child, parent in D["role_grants"]:
        if child in is_db and parent not in is_db:
            EFF.append({"priv": "USAGE", "type": "DATABASE", "name": child.split(".")[0], "role": parent, "via": "database role " + child})

    def closure(start, mode):
        seen, frm, q = {}, {}, []
        for r in start:
            if r not in seen:
                seen[r] = 1; frm[r] = None; q.append(r)
        if mode != "noinherit":
            while q:
                r = q.pop(0)
                for k in kids.get(r, []):
                    if k not in seen:
                        seen[k] = 1; frm[k] = r; q.append(k)
            if "PUBLIC" not in seen:
                seen["PUBLIC"] = 1; frm["PUBLIC"] = "(every role)"
        return {"set": seen, "from": frm}

    def find(cl, privs, typ, name):
        for e in EFF:
            if e["type"] == typ and e["name"] == name and e["role"] in cl["set"] and (privs == "ANY" or e["priv"] in privs):
                return e
        return None

    def evaluate(req, mode="correct", extra=None):
        u = D["users"][req["user"]]
        granted = list(u["roles"])
        for r in extra or []:
            if r not in granted:
                granted.append(r)
        st = {"allow": True, "missing": None}

        def need(label, hit):
            if not hit and st["allow"]:
                st["allow"] = False; st["missing"] = label

        a, o = req["action"], req["object"]
        if a == "USE ROLE":
            if o in is_db:
                return False
            return o in closure(granted, mode)["set"]
        if req["primary"] not in granted:
            return False
        is_create = a.startswith("CREATE")
        active = [req["primary"]]
        if req["secondary"] == "ALL" and (not is_create or mode == "seccreate"):
            for r in granted:
                if r not in active:
                    active.append(r)
        cl = closure(active, mode)
        nousage = mode == "nousage"
        if a in ("SELECT", "INSERT"):
            p = o.split(".")
            db, sch = p[0], p[0] + "." + p[1]
            need("obj", find(cl, [a, "OWNERSHIP"], "TABLE", o))
            if not nousage:
                need("db", find(cl, "ANY", "DATABASE", db))
                need("schema", find(cl, "ANY", "SCHEMA", sch))
            if req["warehouse"]:
                need("wh", find(cl, ["USAGE", "OWNERSHIP"], "WAREHOUSE", req["warehouse"]))
        elif a == "CREATE TABLE":
            need("create", find(cl, ["CREATE TABLE", "OWNERSHIP"], "SCHEMA", o))
            if not nousage:
                need("db", find(cl, "ANY", "DATABASE", o.split(".")[0]))
        elif a == "CREATE SCHEMA":
            need("create", find(cl, ["CREATE SCHEMA", "OWNERSHIP"], "DATABASE", o))
        elif a in ("CREATE SHARE", "CREATE DATABASE"):
            need("create", find(cl, [a], "ACCOUNT", o))
        elif a == "GRANT SELECT":
            pp = o.split(".")
            schema = OBJ["SCHEMA:" + pp[0] + "." + pp[1]]
            mg = find(cl, ["MANAGE GRANTS"], "ACCOUNT", "quillbank")
            if mg:
                need("mg", mg)
            elif schema.get("managed"):
                need("schema owner", find(cl, ["OWNERSHIP"], "SCHEMA", schema["name"]))
            else:
                need("owner", find(cl, ["OWNERSHIP"], "TABLE", o))
        else:
            raise ValueError(a)
        return st["allow"]

    def verdict(c, mode="correct", extra=None):
        return "allow" if evaluate(c, mode, extra) else "deny"

    def reach(roles):
        cl = closure(roles, "correct")
        return len({(e["priv"], e["type"], e["name"]) for e in EFF if e["role"] in cl["set"]})

    def run():
        out = {"verdicts": {}, "scores": {}, "failing": {}}
        for m in ("correct", "noinherit", "nousage", "seccreate"):
            ok, fail = 0, []
            for c in D["cases"]:
                v = verdict(c, m)
                if m == "correct":
                    out["verdicts"][c["id"]] = v
                if v == c["expect"]:
                    ok += 1
                else:
                    fail.append(c["id"])
            out["scores"][m] = ok
            out["failing"][m] = fail
        A = D["antilever"]
        ac = next(c for c in D["cases"] if c["id"] == A["case"])
        u = D["users"][A["user"]]
        out["antilever"] = {"case": A["case"], "before": verdict(ac), "after": verdict(ac, extra=[A["role"]]),
                            "privs_before": reach(u["roles"]), "privs_after": reach(u["roles"] + [A["role"]]),
                            "total_cases": len(D["cases"]),
                            "cases_flipped": [c["id"] for c in D["cases"] if c["user"] == A["user"] and verdict(c) != verdict(c, extra=[A["role"]])]}
        out["eff_size"] = len(EFF)
        return out

    return run


def main():
    D = json.load(open(os.path.join(H, "roles-fixture.json")))
    out = make(D)()
    if "--json" in sys.argv:
        print(json.dumps(out, indent=1))
        return
    for c in D["cases"]:
        v = out["verdicts"][c["id"]]
        print("%s %-4s %-15s %-4s %-15s %-31s %-6s %s" % (c["id"], c["user"], c["primary"], c["secondary"], c["action"],
              c["object"], v, "" if v == c["expect"] else "MISMATCH expected " + c["expect"]))
    print("scores", out["scores"], "of", len(D["cases"]))
    print("failing under each break", out["failing"])
    print("antilever", out["antilever"])


if __name__ == "__main__":
    main()
