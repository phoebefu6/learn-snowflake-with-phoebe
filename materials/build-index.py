"""Writes index.html. Session cards, paths and the knowledge map data come from one list;
the map data is serialised with json.dumps (never an f-string). Run: python build-index.py index-style.txt"""
import json, os, sys, html
REPO = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
STYLE = open(os.path.join(os.path.dirname(os.path.abspath(__file__)), sys.argv[1] if len(sys.argv) > 1 else "index-style.txt")).read()

LEADER = [
  ("a1-what-snowflake-is-to-a-data-team.html", "🗺️", "What Snowflake is to a data team", "#34D399",
   "Storage, compute and cloud services as three layers billed apart, the account, database and schema containers, the editions, the three clouds, and the three lines of the bill.",
   "start", ["Three layers", "Editions"]),
  ("a2-warehouses-and-the-credit-bill.html", "🧮", "Warehouses and the credit bill", "#34D399",
   "Sizes that double, per-second billing with a 60-second minimum, auto-suspend, scaling up against scaling out, resource monitors and budgets, with a live credits meter.",
   None, ["Auto-suspend", "Multi-cluster"]),
  ("a3-roles-grants-and-who-sees-what.html", "🔐", "Roles, grants and who sees what", "#FBBF24",
   "Privileges to roles, roles to users and to roles, the system roles, ownership, and why ACCOUNTADMIN is not a daily role, with a live grant resolver.",
   None, ["Role hierarchy", "Least privilege"]),
  ("a4-protecting-the-data-you-keep.html", "🛡️", "Protecting the data you keep", "#FBBF24",
   "Masking and row access policies, tags, Time Travel and Fail-safe, zero-copy clones, and what each one costs in storage.",
   None, ["Masking", "Time Travel"]),
  ("a5-sharing-without-copying.html", "🤝", "Sharing without copying", "#FB923C",
   "Secure Data Sharing, reader accounts, listings and the Marketplace, clean rooms, and what changes when the consumer sits in another region.",
   None, ["Secure shares", "Listings"]),
  ("a6-ai-on-governed-data.html", "🤖", "AI on governed data", "#F87171",
   "Cortex AI Functions, Cortex Search and Analyst, Snowflake CoWork (formerly Snowflake Intelligence), token billing, and Quillbank's platform on one scorecard.",
   "capstone", ["Cortex AI Functions", "Scorecard"]),
]
BUILDER = [
  ("b1-your-trial-account-and-snowsight.html", "🧱", "Your trial account and Snowsight", "#34D399",
   "A 30-day trial, the four parts of a session's context, a warehouse that suspends itself, a resource monitor, and the first table.",
   "start", ["Session context", "Resource monitor"]),
  ("b2-loading-data-with-stages-and-copy.html", "📥", "Loading data with stages and COPY", "#34D399",
   "Stages, file formats and COPY INTO, error handling, Snowpipe, and JSON as VARIANT flattened, with the flattening run locally in DuckDB.",
   None, ["COPY INTO", "VARIANT"]),
  ("b3-sizing-and-the-query-profile.html", "📈", "Sizing and the query profile", "#FBBF24",
   "Reading the query profile, partition pruning, the result and warehouse caches, clustering, and one query timed on three sizes.",
   None, ["Query profile", "Pruning"]),
  ("b4-building-the-role-hierarchy.html", "🛂", "Building the role hierarchy", "#FBBF24",
   "Functional roles under SYSADMIN, future grants, managed access schemas, database roles and secondary roles, tested as each persona.",
   None, ["Future grants", "Secondary roles"]),
  ("b5-streams-tasks-and-dynamic-tables.html", "🔁", "Streams, tasks and dynamic tables", "#FB923C",
   "Change capture with streams, scheduled tasks and task graphs, dynamic tables and target lag, and what a one-minute schedule costs.",
   None, ["Streams", "Target lag"]),
  ("b6-masking-row-access-and-recovery.html", "🕶️", "Masking, row access and recovery", "#FB923C",
   "A masking policy on email, a row access policy by region, Time Travel queries, UNDROP and a zero-copy clone.",
   None, ["Policies", "UNDROP and clones"]),
  ("b7-snowpark-python-and-notebooks.html", "🐍", "Snowpark Python and Notebooks", "#FB923C",
   "DataFrames that push down as SQL, Snowpark's local testing mode run on a laptop, and Notebooks in Workspaces.",
   None, ["DataFrames", "Local testing"]),
  ("b8-the-credits-and-roles-bench.html", "🎛️", "The credits and roles bench", "#F87171",
   "A credits meter on a constructed day and a grant resolver checked against 38 cases, each with an anti-lever and three break buttons, then an AI summary shared without a copy.",
   "capstone", ["Credits ladder", "Grant resolver"]),
]

def cards(rows, track):
    out = []
    for i, (f, icon, title, diff, blurb, flag, _) in enumerate(rows, 1):
        label = f"{track} session {i}" + (" · start here" if flag == "start" else "")
        meta = ""
        if flag == "start":
            meta = '\n        <span class="meta"><span class="pill amber">▶ Start here</span></span>'
        elif flag == "capstone":
            meta = f'\n        <span class="meta"><span class="pill amber">the {track.lower()} capstone</span></span>'
        out.append(f'''      <a class="course-card" href="courses/{f}" style="--diff:{diff}">
        <span class="cicon">{icon}</span>
        <span class="cnum">{label}</span>
        <h3>{html.escape(title)}</h3>
        <p>{html.escape(blurb)}</p>{meta}
      </a>''')
    return "\n".join(out)

SHORT = {"What Snowflake is to a data team": "What Snowflake is", "Warehouses and the credit bill": "Credit bill",
         "Roles, grants and who sees what": "Roles and grants", "Protecting the data you keep": "Protecting data",
         "Sharing without copying": "Sharing", "AI on governed data": "AI on governed data",
         "Your trial account and Snowsight": "Trial + Snowsight", "Loading data with stages and COPY": "Stages + COPY",
         "Sizing and the query profile": "Sizing + profile", "Building the role hierarchy": "Role hierarchy",
         "Streams, tasks and dynamic tables": "Streams + tasks", "Masking, row access and recovery": "Policies + recovery",
         "Snowpark Python and Notebooks": "Snowpark", "The credits and roles bench": "The bench"}
mm = {"title": "Snowflake for\nData & AI Teams", "centerColor": "#11567F", "sessions": []}
for rows in (LEADER, BUILDER):
    for f, icon, title, diff, blurb, flag, concepts in rows:
        mm["sessions"].append({"label": SHORT.get(title, title), "href": "courses/" + f, "color": diff,
                               "concepts": [{"label": c, "href": "courses/" + f} for c in concepts]})

L = lambda i: "courses/" + LEADER[i - 1][0]
B = lambda i: "courses/" + BUILDER[i - 1][0]
def path(name, steps, note):
    parts = []
    for i, (href, lab) in enumerate(steps):
        if i: parts.append('        <span class="parr">→</span>')
        parts.append(f'        <a class="pstep" href="{href}">{lab}</a>')
    return f'      <div class="path"><b>{name}</b>\n' + "\n".join(parts) + f'\n        <span style="font-size:.82rem;color:var(--muted)">{note}</span>\n      </div>'

PAGE = f'''<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<!-- social:start -->
<meta name="description" content="Fourteen sessions on Snowflake for data and AI teams: the three layers and the editions, warehouses and the credit bill, roles and grants, protecting and sharing data, Cortex AI on governed data, and builder sessions in a 30-day trial ending in a credits and roles bench.">
<meta property="og:type" content="website">
<meta property="og:site_name" content="Learn with Phoebe">
<meta property="og:title" content="Snowflake for Data &amp; AI Teams - Learn with Phoebe">
<meta property="og:description" content="Auto-suspend 600 to 60 seconds takes a constructed retail day from 16.972 to 13.073 credits; never suspending costs 145.386. Granting ACCOUNTADMIN to one analyst takes her from 7 privileges to 45.">
<meta property="og:url" content="https://phoebefu6.github.io/learn-snowflake-with-phoebe/">
<meta property="og:image" content="https://phoebefu6.github.io/learn-snowflake-with-phoebe/assets/og-cover.png">
<meta name="twitter:card" content="summary_large_image">
<meta name="twitter:title" content="Snowflake for Data &amp; AI Teams - Learn with Phoebe">
<meta name="twitter:description" content="Warehouses, credits, roles, policies, sharing, Snowpark and Cortex AI for data teams, with a bench that computes the bill and the grants.">
<meta name="twitter:image" content="https://phoebefu6.github.io/learn-snowflake-with-phoebe/assets/og-cover.png">
<!-- social:end -->
<title>Learn Snowflake with Phoebe</title>
<link rel="stylesheet" href="assets/style.css?v=1">
{STYLE}
</head>
<body>

<header class="masthead">
  <div class="wrap">
    <div class="eyebrow">Learn with Phoebe · Data Engineering</div>
    <h1>Snowflake for <span class="accent">Data &amp; AI Teams</span></h1>
    <p class="sub">Snowflake keeps one copy of your data and lets any number of warehouses read it, each billed in credits by the second while it runs, and every request is checked against a graph of roles. Six leader sessions teach a data leader to read that in every proposal and every bill, with no code and no account. Eight builder sessions do the work in a 30-day trial and on a laptop, on the constructed Quillbank Outfitters, and end in a bench that prices a whole day of warehouses and resolves access the way Snowflake documents it.</p>
    <div class="stats-row">
      <div class="stat"><b data-count="14">14</b><span>sessions, two tracks</span></div>
      <div class="stat"><b data-count="38">38</b><span>access cases on the bench</span></div>
      <div class="stat"><b data-count="2130">2130</b><span>queries in the constructed day</span></div>
      <div class="stat"><b data-count="6">6</b><span>build-alongs really run</span></div>
      <div class="stat"><b data-count="45">45</b><span>min per session</span></div>
    </div>
  </div>
</header>

<main class="wrap">

  <section class="section">
    <div class="paths" style="margin-top:0">
      <h2>Leader track 🧭 <span style="font-size:.85rem;font-weight:600;color:var(--muted)">· six sessions, no code, no account</span></h2>
      <p class="plede">For data and AI leaders, managers and architects who sign off on platform plans and bills. What Snowflake is, where the credits go, who sees what, how data is protected and shared, and what AI on governed data costs.</p>
    </div>

    <div class="course-grid">
{cards(LEADER, "Leader")}
    </div>
  </section>

  <section class="section">
    <div class="paths" style="margin-top:0">
      <h2>Builder track 🔬 <span style="font-size:.85rem;font-weight:600;color:var(--muted)">· eight sessions, a 30-day trial and a laptop</span></h2>
      <p class="plede">SQL for your trial worksheet, shown and labelled, with a credit budget on every page computed by the bench's own engine. DuckDB, Snowpark's local testing mode and the engines themselves really run on a laptop, versions named.</p>
    </div>

    <div class="course-grid">
{cards(BUILDER, "Builder")}
    </div>
    <p class="bench-link"><a href="courses/b8-the-credits-and-roles-bench.html#bench">🎛️ Open the credits and roles bench →</a></p>

    <div class="diff-legend">
      <span><i style="background:#34D399"></i>start here</span>
      <span><i style="background:#FBBF24"></i>foundations</span>
      <span><i style="background:#FB923C"></i>hands-on</span>
      <span><i style="background:#F87171"></i>advanced and capstone</span>
    </div>
  </section>

  <section class="section">
    <div class="paths">
      <h2>Choose your path 🗺️</h2>
      <p class="plede">Three doors into the same platform. Each track starts at its own session 1, because the layers and the meter are what make the rest arguable.</p>
{path("💼 I sign off on the Snowflake bill", [(L(1), "L1"), (L(2), "L2"), (L(3), "L3"), (L(6), "L6")], "the layers, the credits, who sees what, then the scorecard")}
{path("🤖 I am putting AI on Snowflake", [(L(1), "L1"), (L(4), "L4"), (L(6), "L6"), (B(7), "B7"), (B(8), "B8")], "the layers, protection, Cortex, Snowpark, then the bench")}
{path("🔬 I build the pipelines", [(B(1), "B1"), (B(2), "B2"), (B(3), "B3"), (B(5), "B5"), (B(8), "B8")], "trial, loading, sizing, pipelines, then the bench")}
    </div>
  </section>

  <section class="section">
    <div class="paths" style="margin-top:0">
      <h2>Your passport 🎫</h2>
      <p class="plede">Clear all three quiz questions in a session and it gets stamped. Fourteen stamps across both tracks, and they live in this browser only.</p>
    </div>
    <div class="pp-strip"></div>
  </section>

  <section class="section">
    <div class="paths" style="margin-top:0">
      <h2>What is real here 🧾</h2>
      <p class="plede">Pages about bills and permissions should be exact about which of their own numbers are computed, which are priced, and which are modelled.</p>
    </div>
    <table class="clean">
      <tr><th>Claim</th><th>Status</th></tr>
      <tr><td>The credits meter</td><td>Follows Snowflake's documented billing: credits per hour by size, per-second billing with a 60-second minimum per start, auto-suspend, per-cluster billing and the 10% cloud services adjustment. A Python twin reproduces every ladder number. Multi-cluster start and stop timings are modelled and labelled</td></tr>
      <tr><td>The grant resolver</td><td>Written to Snowflake's documented access control: role inheritance, the USAGE chain, ownership, primary and secondary roles, future grants, managed access schemas and database roles. Checked against 38 cases in the browser and in Python, and shown failing when deliberately broken</td></tr>
      <tr><td>Every price</td><td>Enterprise on-demand, AWS US East (Northern Virginia), from the Snowflake Service Consumption Table effective 3 December 2026, read 7 December 2026. Contracts and regions differ: re-verify before relying on them</td></tr>
      <tr><td>Builder outputs</td><td>Laptop steps (DuckDB, Snowpark local testing, the two engines in Python) were really run, versions named. SQL that needs Snowflake is shown, with replies marked "expected, your numbers will differ"</td></tr>
      <tr><td>Quillbank Outfitters</td><td>Constructed: a fictional online outdoor-gear retailer, its account, roles, people, data and workload</td></tr>
    </table>
  </section>

  <section class="section mm-section">
    <h2>The knowledge map 🧠</h2>
    <p class="mm-lede">Both tracks at a glance - hover a session to spotlight its concepts, click any node to jump in.</p>
    <div class="mm-wrap"><div id="mindmap"></div></div>
  </section>

  <footer class="pagefoot">
    <span>learn-snowflake-with-phoebe · by Phoebe Fu &nbsp;·&nbsp; 📚 <a href="https://phoebefu6.github.io/learn-with-phoebe/">Learn with Phoebe ↗</a></span>
    <span>Neighbours on the shelf: <a href="https://phoebefu6.github.io/learn-databricks-with-phoebe/">Databricks ↗</a> &nbsp;·&nbsp; <a href="https://phoebefu6.github.io/learn-data-warehouse-with-phoebe/">Data Warehouse ↗</a> &nbsp;·&nbsp; <a href="https://phoebefu6.github.io/learn-data-access-control-with-phoebe/">Data Access Control ↗</a> &nbsp;·&nbsp; <a href="https://phoebefu6.github.io/learn-sql-with-phoebe/">SQL ↗</a></span>
  </footer>

</main>

<script>
window.MINDMAP_DATA = {json.dumps(mm, indent=2, ensure_ascii=False)};
</script>
<script src="assets/app.js?v=1"></script>
<script src="assets/mindmap.js?v=1"></script>
</body>
</html>
'''
open(os.path.join(REPO, "index.html"), "w").write(PAGE)
print("index.html written", len(PAGE))
