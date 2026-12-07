// Runs assets/snowflake-credits.js on materials/quillbank-day.json in node and prints the ladder, the three
// break modes and the builder-session budgets as JSON (compare with credits_ref.py --json).
const path = require("path");
const S = require(path.join(__dirname, "..", "assets", "snowflake-credits.js"));
const D = require(path.join(__dirname, "quillbank-day.json"));
const out = {};
for (const m of ["correct", "hourly", "nomin", "nocs"]) out[m] = S.ladder(D, m);
out.sweep = S.sweep(D);
out.sessions = S.sessions(D);
console.log(JSON.stringify(out, null, 1));
