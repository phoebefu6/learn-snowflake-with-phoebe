"""Build the constructed Quillbank Outfitters day (seeded) for the credits engine.
Writes materials/quillbank-day.json and assets/snowflake-credits-data.js (json.dumps, never string interpolation).
Every number here is CONSTRUCTED for teaching. Rates come from materials/credit-prices-2026-12-07.json,
which was read from the Snowflake Service Consumption Table (effective 3 December 2026) on 7 December 2026.

Query fields (all integers): id, kind, arr (second of day, or -1 when it waits for `after`), after (id or -1),
work (runtime in seconds on an X-Small cluster), par (per-mille of the work that parallelises across a bigger
warehouse), cs (milliseconds of cloud services time the query uses)."""
import json, os, random

H = os.path.dirname(os.path.abspath(__file__))
R = os.path.dirname(H)
rng = random.Random(20261207)
Q = []

def add(kind, arr, work, par, cs, after=-1):
    Q.append({"id": len(Q), "kind": kind, "arr": arr, "after": after, "work": work, "par": par, "cs": cs})

def hms(h, m=0, s=0):
    return h * 3600 + m * 60 + s

# 1. The nightly transform batch: 12 dependent steps from 02:00 (each starts when the previous one ends).
prev = -1
for i in range(12):
    work = rng.randint(300, 900)
    if prev < 0:
        add("batch", hms(2), work, 950, 1500)
    else:
        add("batch", -1, work, 950, 1500, after=prev)
    prev = len(Q) - 1

# 2. Loads: a COPY every 30 minutes, 00:15 to 23:45, listing many small files (cloud-services heavy).
for i in range(48):
    add("load", hms(0, 15) + i * 1800 + rng.randint(0, 20), rng.randint(25, 45), 600, 9000)

# 3. Ad hoc analyst queries, 09:00 to 18:00.
for i in range(60):
    add("adhoc", rng.randint(hms(9), hms(18)), rng.randint(10, 60), 700, 400)

# 4. BI dashboards: about one query a minute 08:00 to 19:00, and the 09:00 to 09:45 Monday-morning peak.
t = hms(8)
while t < hms(19):
    add("bi", t + rng.randint(0, 59), rng.randint(20, 40), 900, 300)
    t += 60
for minute in range(45):
    for j in range(30):
        add("bi", hms(9, minute) + rng.randint(0, 59), rng.randint(20, 40), 900, 300)

# Ids must stay the array index; arrival-sorted processing happens inside the engines.
assert all(q["id"] == i for i, q in enumerate(Q))

# 5. Builder-session budgets: what one 45-minute builder session runs on a trial warehouse (constructed).
#    Each session is a small plan simulated by the same engine over a one-hour window.
srng = random.Random(45)
def burst(n, lo, hi, w0, w1, par=500, cs=200, start=60, span=1500):
    return [{"arr": start + srng.randint(0, span), "work": srng.randint(lo, hi), "par": par, "cs": cs} for _ in range(n)]
SESSIONS = {
    "b1": {"what": "about 25 short statements: context, CREATE DATABASE/SCHEMA/TABLE, INSERT, SELECT",
           "whs": [{"name": "LEARN_WH", "size": "XS", "as": 60, "q": burst(25, 1, 5, 0, 0)}]},
    "b2": {"what": "about 20 statements plus 6 COPY INTO loads and the FLATTEN queries",
           "whs": [{"name": "LOAD_WH", "size": "XS", "as": 60, "q": burst(20, 1, 6, 0, 0) + burst(6, 20, 60, 0, 0, par=600, cs=3000)}]},
    "b3": {"what": "one 240-second query run once each on XS, S and M (cache off), plus 15 small queries",
           "whs": [{"name": "SIZE_XS", "size": "XS", "as": 60, "q": [{"arr": 300, "work": 240, "par": 900, "cs": 500}] + burst(15, 1, 6, 0, 0)},
                   {"name": "SIZE_S", "size": "S", "as": 60, "q": [{"arr": 700, "work": 240, "par": 900, "cs": 500}]},
                   {"name": "SIZE_M", "size": "M", "as": 60, "q": [{"arr": 1000, "work": 240, "par": 900, "cs": 500}]}]},
    "b4": {"what": "about 10 test SELECTs as each persona (GRANT and SHOW run in cloud services, not on the warehouse)",
           "whs": [{"name": "LEARN_WH", "size": "XS", "as": 60, "q": burst(10, 1, 3, 0, 0)}]},
    "b5": {"what": "a task every minute for 20 minutes and a dynamic table refreshing at a 1-minute lag, then suspended",
           "whs": [{"name": "TRANSFORM_WH", "size": "XS", "as": 60,
                    "q": [{"arr": 300 + 60 * i, "work": 5, "par": 500, "cs": 300} for i in range(20)] +
                         [{"arr": 330 + 60 * i, "work": 8, "par": 500, "cs": 300} for i in range(20)]}]},
    "b6": {"what": "about 20 queries testing masking, row access, AT/BEFORE, UNDROP and a clone",
           "whs": [{"name": "LEARN_WH", "size": "XS", "as": 60, "q": burst(20, 2, 6, 0, 0)}]},
    "b7": {"what": "about 15 Snowpark DataFrame actions pushed down as SQL",
           "whs": [{"name": "DS_WH", "size": "XS", "as": 60, "q": burst(15, 5, 20, 0, 0, par=800)}]},
    "b8": {"what": "about 10 queries for the capstone; AI function credits are billed separately and not modelled",
           "whs": [{"name": "LEARN_WH", "size": "XS", "as": 60, "q": burst(10, 5, 15, 0, 0)}]},
}

prices = json.load(open(os.path.join(H, "credit-prices-2026-12-07.json")))
rates = prices["warehouse_credits_per_hour"]
DATA = {
    "_note": "Constructed Quillbank Outfitters day for teaching. Rates read from the Snowflake Service Consumption Table "
             "(effective 3 December 2026), retrieved 7 December 2026; re-verify before delivery.",
    "retrieved": prices["retrieved"],
    "price": {"edition": "Enterprise", "cloud": prices["cloud"], "region": prices["region"],
              "usd_per_credit": prices["on_demand_usd_per_credit"]["Enterprise"],
              "all_editions": prices["on_demand_usd_per_credit"]},
    "sizes": ["XS", "S", "M", "L", "XL", "2XL", "3XL", "4XL", "5XL", "6XL"],
    "rates": {"gen1": rates["gen1"], "gen2": {k: v for k, v in rates["gen2"].items() if v is not None}},
    "cloud_services_credits_per_hour": 4.4,
    "slots_per_cluster": 8,
    "standard_idle_shutdown_s": 120,
    "economy_minutes_of_work_s": 360,
    "day_s": 86400,
    "queries": Q,
    "sessions": SESSIONS,
    "session_window_s": 3600,
}
json.dump(DATA, open(os.path.join(H, "quillbank-day.json"), "w"), indent=0)
with open(os.path.join(R, "assets", "snowflake-credits-data.js"), "w") as f:
    f.write("/* learn-snowflake-with-phoebe - constructed Quillbank day + rates for snowflake-credits.js. "
            "Generated by materials/build_workload.py; do not edit by hand. */\n")
    f.write("window.SNOWFLAKE_CREDITS_DATA = " + json.dumps(DATA, separators=(",", ":")) + ";\n")
from collections import Counter
print(len(Q), "queries", dict(Counter(q["kind"] for q in Q)))
