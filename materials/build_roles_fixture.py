"""Build the constructed Quillbank Outfitters access-control fixture for the role and grant resolver.
Writes materials/roles-fixture.json and assets/snowflake-roles-data.js (json.dumps only).
Every object, role, user and grant is CONSTRUCTED. Each test case cites the documented rule it applies
(F-numbers point at materials/sources/access.md, read at docs.snowflake.com on 7 December 2026)."""
import json, os

H = os.path.dirname(os.path.abspath(__file__))
R = os.path.dirname(H)

account_roles = ["ACCOUNTADMIN", "SECURITYADMIN", "USERADMIN", "SYSADMIN", "PUBLIC",
                 "LOADER", "TRANSFORMER", "ANALYST", "FINANCE_ANALYST", "DATA_SCIENTIST", "SUPPLIER_SHARE_ADMIN"]
database_roles = ["ANALYTICS.SALES_READER"]

# [child, parent]: the child role is granted to the parent, so the parent inherits the child's privileges.
role_grants = [
    ["SYSADMIN", "ACCOUNTADMIN"], ["SECURITYADMIN", "ACCOUNTADMIN"], ["USERADMIN", "SECURITYADMIN"],
    ["LOADER", "SYSADMIN"], ["TRANSFORMER", "SYSADMIN"], ["DATA_SCIENTIST", "SYSADMIN"],
    ["FINANCE_ANALYST", "SYSADMIN"], ["SUPPLIER_SHARE_ADMIN", "SYSADMIN"],
    ["ANALYST", "TRANSFORMER"], ["ANALYST", "DATA_SCIENTIST"],
    ["ANALYTICS.SALES_READER", "DATA_SCIENTIST"],
]

users = {
    "ava": {"what": "analyst", "roles": ["ANALYST"]},
    "ben": {"what": "data engineer", "roles": ["LOADER", "TRANSFORMER", "SYSADMIN"]},
    "chen": {"what": "data scientist", "roles": ["DATA_SCIENTIST"]},
    "dee": {"what": "finance analyst", "roles": ["FINANCE_ANALYST"]},
}

# Objects. seq = when it was created (grants and future grants carry a seq too).
objects = [
    {"type": "ACCOUNT", "name": "quillbank", "owner": "ACCOUNTADMIN", "seq": 0},
    {"type": "WAREHOUSE", "name": "LOAD_WH", "owner": "SYSADMIN", "seq": 1},
    {"type": "WAREHOUSE", "name": "TRANSFORM_WH", "owner": "SYSADMIN", "seq": 1},
    {"type": "WAREHOUSE", "name": "BI_WH", "owner": "SYSADMIN", "seq": 1},
    {"type": "WAREHOUSE", "name": "DS_WH", "owner": "SYSADMIN", "seq": 1},
    {"type": "DATABASE", "name": "RAW", "owner": "SYSADMIN", "seq": 1},
    {"type": "DATABASE", "name": "ANALYTICS", "owner": "SYSADMIN", "seq": 1},
    {"type": "DATABASE", "name": "SHARED_SUPPLIERS", "owner": "SUPPLIER_SHARE_ADMIN", "seq": 1},
    {"type": "SCHEMA", "name": "RAW.ORDERS", "owner": "LOADER", "seq": 1, "managed": False},
    {"type": "SCHEMA", "name": "RAW.WEB", "owner": "LOADER", "seq": 1, "managed": False},
    {"type": "SCHEMA", "name": "ANALYTICS.SALES", "owner": "TRANSFORMER", "seq": 1, "managed": False},
    {"type": "SCHEMA", "name": "ANALYTICS.FINANCE", "owner": "SYSADMIN", "seq": 1, "managed": True},
    {"type": "TABLE", "name": "RAW.ORDERS.ORDERS", "owner": "LOADER", "seq": 1},
    {"type": "TABLE", "name": "RAW.ORDERS.ORDER_LINES", "owner": "LOADER", "seq": 1},
    {"type": "TABLE", "name": "RAW.ORDERS.CUSTOMERS", "owner": "LOADER", "seq": 1},
    {"type": "TABLE", "name": "RAW.WEB.EVENTS", "owner": "LOADER", "seq": 1},
    {"type": "TABLE", "name": "ANALYTICS.SALES.ORDERS", "owner": "TRANSFORMER", "seq": 5},
    {"type": "TABLE", "name": "ANALYTICS.SALES.PRODUCTS", "owner": "TRANSFORMER", "seq": 5},
    {"type": "TABLE", "name": "ANALYTICS.SALES.REVIEWS", "owner": "TRANSFORMER", "seq": 5},
    {"type": "TABLE", "name": "ANALYTICS.FINANCE.ORDER_LINES", "owner": "TRANSFORMER", "seq": 5},
]

def g(priv, typ, name, role):
    return {"priv": priv, "type": typ, "name": name, "role": role, "seq": 2}

grants = [
    g("MANAGE GRANTS", "ACCOUNT", "quillbank", "SECURITYADMIN"),
    g("CREATE USER", "ACCOUNT", "quillbank", "USERADMIN"), g("CREATE ROLE", "ACCOUNT", "quillbank", "USERADMIN"),
    g("CREATE DATABASE", "ACCOUNT", "quillbank", "SYSADMIN"), g("CREATE WAREHOUSE", "ACCOUNT", "quillbank", "SYSADMIN"),
    g("CREATE SHARE", "ACCOUNT", "quillbank", "SUPPLIER_SHARE_ADMIN"),
    g("USAGE", "WAREHOUSE", "LOAD_WH", "LOADER"), g("USAGE", "WAREHOUSE", "TRANSFORM_WH", "TRANSFORMER"),
    g("USAGE", "WAREHOUSE", "BI_WH", "ANALYST"), g("USAGE", "WAREHOUSE", "BI_WH", "FINANCE_ANALYST"),
    g("USAGE", "WAREHOUSE", "DS_WH", "DATA_SCIENTIST"),
    g("USAGE", "DATABASE", "RAW", "LOADER"), g("USAGE", "DATABASE", "RAW", "TRANSFORMER"), g("USAGE", "DATABASE", "RAW", "DATA_SCIENTIST"),
    g("USAGE", "SCHEMA", "RAW.ORDERS", "TRANSFORMER"), g("USAGE", "SCHEMA", "RAW.WEB", "TRANSFORMER"),
    g("USAGE", "SCHEMA", "RAW.WEB", "DATA_SCIENTIST"),
    g("SELECT", "TABLE", "RAW.ORDERS.ORDERS", "TRANSFORMER"), g("SELECT", "TABLE", "RAW.ORDERS.ORDER_LINES", "TRANSFORMER"),
    g("SELECT", "TABLE", "RAW.ORDERS.CUSTOMERS", "TRANSFORMER"), g("SELECT", "TABLE", "RAW.WEB.EVENTS", "TRANSFORMER"),
    g("SELECT", "TABLE", "RAW.ORDERS.ORDERS", "DATA_SCIENTIST"),
    g("SELECT", "TABLE", "RAW.ORDERS.ORDER_LINES", "ANALYST"),
    g("USAGE", "DATABASE", "ANALYTICS", "ANALYST"), g("USAGE", "DATABASE", "ANALYTICS", "FINANCE_ANALYST"),
    g("USAGE", "DATABASE", "ANALYTICS", "TRANSFORMER"),
    g("USAGE", "SCHEMA", "ANALYTICS.SALES", "ANALYST"), g("USAGE", "SCHEMA", "ANALYTICS.SALES", "FINANCE_ANALYST"),
    g("USAGE", "SCHEMA", "ANALYTICS.FINANCE", "FINANCE_ANALYST"), g("USAGE", "SCHEMA", "ANALYTICS.FINANCE", "TRANSFORMER"),
    g("CREATE TABLE", "SCHEMA", "ANALYTICS.FINANCE", "TRANSFORMER"),
    g("USAGE", "SCHEMA", "ANALYTICS.SALES", "ANALYTICS.SALES_READER"),
    g("SELECT", "TABLE", "ANALYTICS.SALES.REVIEWS", "ANALYTICS.SALES_READER"),
]

# Future grants, defined at seq 3: tables created after them (seq 5) receive them; older tables (seq 1) do not.
future = [
    {"id": "FG1", "priv": "SELECT", "type": "TABLE", "level": "SCHEMA", "container": "ANALYTICS.SALES", "role": "ANALYST", "seq": 3},
    {"id": "FG2", "priv": "SELECT", "type": "TABLE", "level": "DATABASE", "container": "ANALYTICS", "role": "FINANCE_ANALYST", "seq": 3},
    {"id": "FG3", "priv": "SELECT", "type": "TABLE", "level": "SCHEMA", "container": "RAW.WEB", "role": "DATA_SCIENTIST", "seq": 3},
]

RULES = {
    "inherit": "F3.1: privileges of a role are inherited by any roles above it in the hierarchy",
    "usage": "F4.1: a schema object also needs USAGE or any other privilege on the container database and schema",
    "wh": "F4.5: USAGE on a warehouse enables executing queries on it",
    "owner": "F5.1: the owner role can grant privileges on the object it owns",
    "create": "F6.2: authorization to execute CREATE <object> statements comes from the primary role only",
    "secondary": "F6.3: for any other action, a privilege on any active primary or secondary role authorizes it",
    "future": "F7.5: future grants apply only to objects created after the grant",
    "precedence": "F7.2-F7.4: schema-level future grants take precedence; database-level ones are ignored for that schema",
    "managed": "F8.2: in a managed access schema only the schema owner or MANAGE GRANTS can grant",
    "dbrole": "F9.2: database roles cannot be activated directly in a session",
    "dbusage": "F4.4: granting a database role to an account role also grants USAGE on its database",
    "manage": "F2.6: SECURITYADMIN holds MANAGE GRANTS",
    "default": "F1.3: no grant, no access",
    "userroles": "F10.4: a user can activate only roles granted to them",
}

def c(user, primary, secondary, action, obj, wh, expect, rules, grantee=None, note=""):
    return {"user": user, "primary": primary, "secondary": secondary, "action": action, "object": obj,
            "warehouse": wh, "grantee": grantee, "expect": expect, "rules": rules, "note": note}

cases = [
    c("ava", "ANALYST", "ALL", "SELECT", "ANALYTICS.SALES.PRODUCTS", "BI_WH", "allow", ["future", "usage", "wh"], note="schema-level future grant FG1 plus the USAGE chain"),
    c("ava", "ANALYST", "ALL", "SELECT", "ANALYTICS.SALES.REVIEWS", "BI_WH", "allow", ["future", "usage"]),
    c("ava", "ANALYST", "ALL", "SELECT", "RAW.ORDERS.CUSTOMERS", "BI_WH", "deny", ["default", "usage"], note="the anti-lever case"),
    c("ava", "ANALYST", "ALL", "SELECT", "ANALYTICS.FINANCE.ORDER_LINES", "BI_WH", "deny", ["default"]),
    c("ava", "ANALYST", "ALL", "SELECT", "ANALYTICS.SALES.PRODUCTS", "TRANSFORM_WH", "deny", ["wh"]),
    c("ava", "ANALYST", "ALL", "CREATE TABLE", "ANALYTICS.SALES", None, "deny", ["default", "create"]),
    c("ava", "ANALYST", "ALL", "USE ROLE", "SYSADMIN", None, "deny", ["userroles"]),
    c("ava", "ANALYST", "ALL", "SELECT", "ANALYTICS.SALES.PRODUCTS", "DS_WH", "deny", ["wh"]),
    c("ava", "ANALYST", "ALL", "GRANT SELECT", "ANALYTICS.SALES.PRODUCTS", None, "deny", ["owner"], grantee="FINANCE_ANALYST"),
    c("ava", "ANALYST", "ALL", "SELECT", "RAW.ORDERS.ORDER_LINES", "BI_WH", "deny", ["usage"], note="SELECT granted, USAGE on RAW and RAW.ORDERS never granted"),
    c("dee", "FINANCE_ANALYST", "ALL", "SELECT", "ANALYTICS.FINANCE.ORDER_LINES", "BI_WH", "allow", ["future", "usage"], note="database-level future grant FG2; FINANCE has no schema-level one"),
    c("dee", "FINANCE_ANALYST", "ALL", "SELECT", "ANALYTICS.SALES.PRODUCTS", "BI_WH", "deny", ["precedence"], note="FG1 on the schema makes FG2 ignored there"),
    c("dee", "FINANCE_ANALYST", "ALL", "SELECT", "ANALYTICS.SALES.ORDERS", "BI_WH", "deny", ["precedence"]),
    c("dee", "FINANCE_ANALYST", "ALL", "GRANT SELECT", "ANALYTICS.FINANCE.ORDER_LINES", None, "deny", ["managed", "owner"], grantee="ANALYST"),
    c("dee", "FINANCE_ANALYST", "ALL", "SELECT", "ANALYTICS.FINANCE.ORDER_LINES", "TRANSFORM_WH", "deny", ["wh"]),
    c("dee", "FINANCE_ANALYST", "ALL", "USE ROLE", "FINANCE_ANALYST", None, "allow", ["userroles"]),
    c("ben", "TRANSFORMER", "NONE", "GRANT SELECT", "ANALYTICS.FINANCE.ORDER_LINES", None, "deny", ["managed"], grantee="ANALYST", note="TRANSFORMER owns the table, but the schema is managed access"),
    c("ben", "TRANSFORMER", "ALL", "GRANT SELECT", "ANALYTICS.FINANCE.ORDER_LINES", None, "allow", ["managed", "secondary"], grantee="ANALYST", note="secondary SYSADMIN owns the schema"),
    c("ben", "SYSADMIN", "NONE", "GRANT SELECT", "ANALYTICS.FINANCE.ORDER_LINES", None, "allow", ["managed"], grantee="ANALYST"),
    c("ben", "TRANSFORMER", "NONE", "GRANT SELECT", "ANALYTICS.SALES.PRODUCTS", None, "allow", ["owner"], grantee="FINANCE_ANALYST"),
    c("ben", "TRANSFORMER", "ALL", "CREATE TABLE", "RAW.ORDERS", None, "deny", ["create"], note="secondary LOADER owns RAW.ORDERS, but CREATE uses the primary role only"),
    c("ben", "LOADER", "NONE", "CREATE TABLE", "RAW.ORDERS", None, "allow", ["owner", "usage"]),
    c("ben", "TRANSFORMER", "NONE", "CREATE TABLE", "ANALYTICS.FINANCE", None, "allow", ["usage"]),
    c("ben", "TRANSFORMER", "NONE", "SELECT", "RAW.ORDERS.CUSTOMERS", "TRANSFORM_WH", "allow", ["usage", "wh"]),
    c("ben", "TRANSFORMER", "NONE", "INSERT", "RAW.ORDERS.ORDERS", "TRANSFORM_WH", "deny", ["default"]),
    c("ben", "TRANSFORMER", "ALL", "INSERT", "RAW.ORDERS.ORDERS", "TRANSFORM_WH", "allow", ["secondary"], note="secondary LOADER owns the table"),
    c("ben", "TRANSFORMER", "NONE", "SELECT", "ANALYTICS.SALES.PRODUCTS", "BI_WH", "allow", ["inherit"], note="BI_WH comes from ANALYST, granted to TRANSFORMER"),
    c("ben", "SYSADMIN", "NONE", "CREATE SHARE", "quillbank", None, "allow", ["inherit"], note="inherited from SUPPLIER_SHARE_ADMIN"),
    c("ben", "TRANSFORMER", "ALL", "CREATE SHARE", "quillbank", None, "deny", ["create"]),
    c("ben", "SYSADMIN", "NONE", "CREATE DATABASE", "quillbank", None, "allow", ["inherit"]),
    c("ben", "SYSADMIN", "NONE", "SELECT", "ANALYTICS.FINANCE.ORDER_LINES", "BI_WH", "allow", ["inherit"]),
    c("chen", "DATA_SCIENTIST", "ALL", "SELECT", "ANALYTICS.SALES.REVIEWS", "DS_WH", "allow", ["inherit", "dbusage"]),
    c("chen", "DATA_SCIENTIST", "ALL", "SELECT", "ANALYTICS.SALES.PRODUCTS", "DS_WH", "allow", ["inherit", "future"]),
    c("chen", "DATA_SCIENTIST", "ALL", "SELECT", "RAW.WEB.EVENTS", "DS_WH", "deny", ["future"], note="FG3 came after EVENTS was created; existing tables need GRANT ... ON ALL"),
    c("chen", "DATA_SCIENTIST", "ALL", "SELECT", "RAW.ORDERS.ORDERS", "DS_WH", "deny", ["usage"], note="SELECT granted, USAGE on schema RAW.ORDERS missing"),
    c("chen", "DATA_SCIENTIST", "ALL", "USE ROLE", "ANALYTICS.SALES_READER", None, "deny", ["dbrole"]),
    c("chen", "DATA_SCIENTIST", "ALL", "CREATE SCHEMA", "ANALYTICS", None, "deny", ["default"]),
    c("chen", "DATA_SCIENTIST", "ALL", "SELECT", "ANALYTICS.FINANCE.ORDER_LINES", "DS_WH", "deny", ["default"]),
]
for i, x in enumerate(cases):
    x["id"] = "c%02d" % (i + 1)

DATA = {"_note": "Constructed Quillbank Outfitters access model. Rules follow Snowflake's documented access control, "
                 "read at docs.snowflake.com on 7 December 2026.",
        "retrieved": "2026-12-07", "account_roles": account_roles, "database_roles": database_roles,
        "role_grants": role_grants, "users": users, "objects": objects, "grants": grants, "future": future,
        "rules": RULES, "cases": cases,
        "antilever": {"user": "ava", "role": "ACCOUNTADMIN", "case": "c03"}}
json.dump(DATA, open(os.path.join(H, "roles-fixture.json"), "w"), indent=1)
with open(os.path.join(R, "assets", "snowflake-roles-data.js"), "w") as f:
    f.write("/* learn-snowflake-with-phoebe - constructed Quillbank access model for snowflake-roles.js. "
            "Generated by materials/build_roles_fixture.py; do not edit by hand. */\n")
    f.write("window.SNOWFLAKE_ROLES_DATA = " + json.dumps(DATA, separators=(",", ":")) + ";\n")
print(len(cases), "cases,", sum(1 for x in cases if x["expect"] == "allow"), "allow")
