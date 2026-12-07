// Runs assets/snowflake-roles.js on materials/roles-fixture.json in node and prints the result as JSON
// (compare with roles_eval.py --json).
const path = require("path");
const R = require(path.join(__dirname, "..", "assets", "snowflake-roles.js"));
const D = require(path.join(__dirname, "roles-fixture.json"));
console.log(JSON.stringify(R.make(D).run(), null, 1));
