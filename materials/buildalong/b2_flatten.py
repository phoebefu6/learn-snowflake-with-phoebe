"""Builder session 2, run locally: the SQL SHAPE of loading clickstream JSON and flattening it.
DuckDB locally, not Snowflake. Snowflake's own version (stage, COPY INTO a VARIANT column, LATERAL FLATTEN)
is on the page as shown-only steps. The three events are constructed Quillbank Outfitters clicks."""
import json, os, tempfile
import duckdb

events = [
    {"session": "s-101", "user": "u-7", "ts": "2026-12-07T09:01:12Z", "page": "/tents/ridge-2p",
     "items": [{"sku": "TENT-R2", "qty": 1, "price": 249.0}]},
    {"session": "s-101", "user": "u-7", "ts": "2026-12-07T09:03:40Z", "page": "/cart",
     "items": [{"sku": "TENT-R2", "qty": 1, "price": 249.0}, {"sku": "STAKE-AL", "qty": 2, "price": 12.5}]},
    {"session": "s-102", "user": "u-9", "ts": "2026-12-07T09:05:02Z", "page": "/boots/trail-low", "items": []},
]
d = tempfile.mkdtemp()
path = os.path.join(d, "events.json")
with open(path, "w") as f:
    for e in events:
        f.write(json.dumps(e) + "\n")

con = duckdb.connect()
print("duckdb", duckdb.__version__)
# 1. Land each line whole, like a single VARIANT column called V.
con.execute("CREATE TABLE events AS SELECT json AS v FROM read_ndjson_objects(?)", [path])
print("rows landed:", con.execute("SELECT count(*) FROM events").fetchone()[0])
# 2. Path access and casting (Snowflake: v:page::string).
print(con.execute("SELECT v->>'session' AS session, v->>'page' AS page FROM events ORDER BY 1, 2").fetchall())
# 3. Flatten the items array to one row per item (Snowflake: LATERAL FLATTEN(input => v:items)).
rows = con.execute("""
    SELECT v->>'session' AS session, it.value->>'sku' AS sku,
           CAST(it.value->>'qty' AS INTEGER) AS qty, CAST(it.value->>'price' AS DECIMAL(9,2)) AS price
    FROM events, json_each(v->'items') AS it
    ORDER BY session, sku""").fetchall()
for r in rows:
    print(r)
print("item rows:", len(rows), "(the empty items array on s-102 produces no row, as FLATTEN does without OUTER => TRUE)")
