# Agent brief - shared by every fan-out page of learn-snowflake-with-phoebe

You are writing static HTML session pages. No servers, no npm. **If your target file already
exists on disk, do not write it; report that and move to your next file.** Write each file, return
its path and one line of coverage. No HTML in your reply.

R = `/Users/phoebe.fu/Documents/Claude_Work/github_repo/learn-snowflake-with-phoebe`

## Read first, in this order

1. Your one-file outline: `R/materials/outlines/<a2..b7>.md`. It is the scope; do not add Parts.
2. The template page for YOUR track. Copy its structure, classes, SVG grammar and quiz markup
   EXACTLY, including 4 options per question:
   - Leader track (a2-a6, no account, no code): `R/courses/a1-what-snowflake-is-to-a-data-team.html`
   - Builder track (b2-b7, 30-day trial + laptop): `R/courses/b1-your-trial-account-and-snowsight.html`
   - The bench page `R/courses/b8-the-credits-and-roles-bench.html` shows how bench numbers are quoted.
3. The source map: every verified number, its evidence tier (S = read at source, R = reported,
   D = derived), per-session facts, seams. `R/materials/official-course-map.md`. Deeper quotes with
   URLs: `R/materials/sources/billing.md`, `access.md`, `platform.md`, `pipelines-ai.md`. Use ONLY
   these numbers and quotes; never invent a statistic; if a fact is missing, teach the uncertainty.
4. Builder pages with a local run: the script and its REAL output, pasted verbatim:
   `R/materials/buildalong/<script>.py` and `R/materials/buildalong/outputs/<script>.txt`.
5. The stylesheet `:root` block for palette tokens: `R/assets/style.css`.

## Page skeleton (keep every component, exactly as in the template)

toolbar (crumb EXACTLY `<a href="../index.html">learn-snowflake-with-phoebe</a> / Leader session N of 6`
or `/ Builder session N of 8`, #toggle-all, #zoom-toggle) · masthead (eyebrow "Learn Snowflake with
Phoebe · Leader track · Session N of 6" or "... · Builder track · Session N of 8", h1 with one
`<span class="accent">`, .sub, .chip-row: level chip 🟢 Foundations (sessions 1-2) / 🟡 Core (3-4) /
🟠 Applied (5-7) / 🔴 Capstone (leader 6), two audience chips as in your template, time chip
"45 min", .agenda a1-a4) · main.wrap · section#intro (Part 0 "Where we start", .lede, .legend pills,
builder pages ONLY: the `.sf-budget` box exactly as b1 shows it, with the numbers your outline gives;
then .callout.win "★ What you walk out with tonight.") · 3 Parts, each `section.section#part-N`
(klabel "Part N · covers ...", h2, `.tag.concept "N min live"`, `.lede`, ONE figure, `details.card`
accordions with `.mode.live` or `.mode.self`, `.mini`, `.caret ▶`, a `.callout.example` with
`span.ex-pill` "Real world" in every Part) · section#demo-1 Build-along (`.tag.demo "★ 22 min ·
everyone builds"`, .lede, ONE figure, `.steps > .step` each with a `.prompt-box.good` + `span.label`,
one `.prompt-box.bad`, one `.callout.tip`) · section#exercise Homework (ol, 4 items, h2 "Before
session N+1") · section#quiz (3 x `.quiz-q data-answer="0-based"`, `p.qtext`, 4 x `button.qopt`
"A · ...", `p.qwhy`; one `p.quiz-score`; vary the correct letter) · section#official, h2 EXACTLY
"What this session teaches, and where it came from", `.covered > .covered-row` (pill solid ✓ / light
◐ + name + note), then the `.mono` line EXACTLY "Every fact on this page, and its verification tier,
is recorded in the course's source map." · section.cheat#cheatsheet (h3 "Leader session N cheat sheet
<span>· pin this</span>" or "Builder session N ...", .grid-2 of six .cheat-item) · `.callout.next`
with `.nx-pill` "Next session" · footer.pagefoot · scripts (see below).

Head: copy the template's social meta block with this page's own title/description/url
(`https://phoebefu6.github.io/learn-snowflake-with-phoebe/courses/<file>`, og:image
`https://phoebefu6.github.io/learn-snowflake-with-phoebe/assets/og-cover.png`);
`<title>Leader session N · Title - learn snowflake with phoebe</title>` (or Builder);
`<link rel="stylesheet" href="../assets/style.css?v=1">`. Nothing else external.

Scripts at the end of body: every page `<script src="../assets/app.js?v=1"></script>`. Leader a2 and
a3 ONLY load, before app.js, in this order: `../assets/snowflake-credits.js?v=1`,
`../assets/snowflake-credits-data.js?v=1`, `../assets/snowflake-roles.js?v=1`,
`../assets/snowflake-roles-data.js?v=1`, `../assets/snowflake-bench.js?v=1`, and carry ONE mount
point: a2 `<div id="sf-credits-mini"></div>`, a3 `<div id="sf-roles-mini"></div>` (the script fills
it; write nothing inside it). Put it in the Part your outline names, after the figure.

First `details.card` in the FIRST Part is `open`; no other. Sentence case headings. Warm
practitioner voice, concrete, never dry. Inside prompt-boxes escape `&` `<` `>`. 450 to 650 lines is
guidance about depth, never a target: never collapse whitespace or drop a component to fit.

## Builder honesty (b2-b7)

These pages were written WITHOUT logging in to Snowflake. Every statement that needs Snowflake goes
in a prompt-box labelled "★ Shown, run it in your trial worksheet · step N", and what comes back in a
box labelled "★ Expected, your numbers will differ · the shape of the reply" that DESCRIBES the shape
(columns, row counts that follow from constructed inputs, status lines). Never invent ids, timings,
credits or generated text as if run. Local runs: show the script split into 2-3 step boxes (keep it
runnable when concatenated), then "★ Step N · <cmd> (real output)" pasted verbatim. Scripts b3, b4,
b5 import the course engines, so their boxes say they were run by the course with its credits or
roles engine (Python 3.11.11, 7 December 2026) and are NOT given a pip install line; never print a
`materials/` path on the page (say "the course's credits engine"). b2 and b7 run on the learner's
laptop: setup box "Step 1 · setup from builder session 1" with `python -m venv .venv && . .venv/bin/activate`
and `pip install duckdb==2.0.1 "snowflake-snowpark-python[pandas]==1.59.0"`. b2's DuckDB box label
says "DuckDB locally, not Snowflake". Every session uses LEARN_WH (X-Small, AUTO_SUSPEND 60) unless the
outline says otherwise, and ends by suspending it.

## Hard rules (a violation is rework)

- NEVER an em dash or en dash, anywhere (prose, code, aria-labels, comments). Hyphen only. Snowflake
  quotes that contain one get a hyphen.
- No meta text: never "this course", "in this course", "the course teaches". Say "these pages" or name
  the session. Exceptions already in the templates: "the course's source map", "the course's credits
  engine", "the course's roles engine".
- Attribution "by Phoebe Fu". Never "built with" a tool.
- Every number comes from the map or is labelled constructed, derived or modelled.
- Prices: ONLY the map's Consumption Table figures (Enterprise 3.00 USD per credit on demand, AWS US
  East; Standard 2.00, Business Critical 4.00, VPS 6.00; storage 23 USD per TB-month; egress 20 and 90
  USD per TB; AI Credit 2.00 USD global), always with "re-verify before delivery".
- Gen2: the Gen2 page and CREATE WAREHOUSE say the default is `GENERATION = '2'`; the Overview page
  still says it is not. Teach the conflict where it matters; Gen2 bills 1.35 x Gen1 on AWS and GCP,
  1.25 x on Azure; NEVER quote a Gen2 speed factor.
- Multi-cluster scaling: ONLY the current wording (Standard starts a cluster "When a query is
  queued"; Economy "at least 6 minutes"). NEVER the old "20 seconds" or "2 to 3 / 5 to 6 checks"
  numbers, and never the Legacy policy (removed).
- Renames, first use on a page: "Snowflake CoWork (formerly Snowflake Intelligence)" (rename is R:
  say "renamed in June 2026, as reported"); "Cortex AI Functions (formerly Cortex AISQL)"; "Legacy
  Notebooks" for the original Notebooks, "Notebooks in Workspaces" for the successor; "Snowflake
  Horizon Catalog". Never "Snowflake Intelligence" alone. Legacy SNOWFLAKE.CORTEX.COMPLETE "will be
  deprecated by the end of 2026"; teach AI_COMPLETE and the AI_ functions.
- Things the map marks R must NOT be stated as Snowflake's words.
- SnowPro Core: the current exam is COF-C03 (domains in map section 3). Never COF-C02 as current.
- NEVER "lottery" or "lotteries". NEVER the bullet "✗" in prose lists (only the `prompt-box bad`
  label pattern). No Chinese terms.
- Seams: link, never teach (map section 1 URLs). RBAC/ABAC theory -> learn-data-access-control;
  dimensional modelling -> learn-data-warehouse; SQL language -> learn-sql; dbt -> learn-analytics-
  engineering; pipeline design -> learn-data-pipelines / learn-data-orchestration; Databricks ->
  learn-databricks; cloud IAM and storage -> learn-aws / learn-gcp / learn-azure (one line each);
  RAG design and model serving -> learn-rag / learn-ai-infra.
- No new CSS classes (only classes in the templates and style.css), no element ids beyond the section
  ids and the two mini mounts. Do not reuse sibling titles.
- Quillbank Outfitters is constructed: say "constructed" on every page. Its account, databases,
  schemas, tables, warehouses, roles, users and future grants are FIXED in map section 0. Never invent
  new users or roles.
- Bench numbers come ONLY from map section 5 (the credits ladder, sweep and session budgets; the 38
  role cases, break counts and anti-lever), and the page links `b8-the-credits-and-roles-bench.html#bench`.

## Figure grammar (hand-drawn, every figure; copy a template figure's defs and style block)

Palette, ONLY these hexes: ink #10222E · muted #4B5E6B · indigo #11567F (fill; white text on it) ·
deep #0A3A57 (text) · sky #29B5E8 (fill or wash ONLY, ink text on it) · mid #1A8CBF (strokes only) ·
soft #8AD3F1 · tint #EAF7FD · sky50 #DDF3FC · faint #B9C9D3 · hairline #E2EBF0 · warm #FF9F36 (fill
only, ink text) · warm ink #8A4500 (text or a dashed stroke) · warm50 #FFF2E3 · `#FFFFFF` · reds
`#991B1B` `#FEF2F2` `#FCA5A5` only for a wrong-way panel. NEVER sky or mid as a text fill; never white
text on sky, mid or warm.

- `<figure class="zoomable">` > `<svg viewBox="0 0 880 H" xmlns="http://www.w3.org/2000/svg" role="img"
  aria-label="the data, not the shape">` > `<defs>` + `<style>` + content, then
  `<figcaption>🔍 Click to zoom - takeaway</figcaption>`. Grow H, never W.
- Prefix unique per figure for every class and id: `<page><letter>` e.g. `a2a`, `b5c` (a, b, c for
  Parts 1-3, d for the build-along). defs: wobble filter `PSk`, hachure `PHc` (one #11567F line,
  opacity .5), arrowhead `PAr`, exactly as the templates. ALL shapes inside ONE filtered `<g>` with
  ink stroke 2; ALL `<text>` outside it, never below 10.5px. Text classes as the templates (.PH .PL
  .PS .PW .PN, .PA deep caption, .PV 800 16-20px deep value, .PB 800 11px warm ink).
- Warm #FF9F36 ONLY for the one thing the figure is about; sky for a secondary highlight; hachure
  for "the data". Arrows reference their OWN figure's marker id.
- Lines and arrows must not pass through text (the gate flags "line-through-text"); stop them at
  box edges. Painted rects must not overlap unless one fully contains the other. Text stays inside
  its box: max chars ≈ (box width - 20) / 7 at 12px, 6.4px/char at 11px; full-width note under 110
  chars; H clears the last text by 8px.
- Draw the MECHANISM (a stream's offset moving, a policy rewriting a column, a grant path), never
  decoration.

## Cross-links (absolute URLs)

learn-aws https://phoebefu6.github.io/learn-aws-with-phoebe/ · learn-gcp https://phoebefu6.github.io/learn-gcp-with-phoebe/ ·
learn-azure https://phoebefu6.github.io/learn-azure-with-phoebe/ · learn-databricks https://phoebefu6.github.io/learn-databricks-with-phoebe/ ·
learn-data-warehouse https://phoebefu6.github.io/learn-data-warehouse-with-phoebe/ · learn-data-access-control
https://phoebefu6.github.io/learn-data-access-control-with-phoebe/ · learn-sql https://phoebefu6.github.io/learn-sql-with-phoebe/ ·
learn-analytics-engineering https://phoebefu6.github.io/learn-analytics-engineering-with-phoebe/ · learn-data-pipelines
https://phoebefu6.github.io/learn-data-pipelines-with-phoebe/ · learn-data-orchestration https://phoebefu6.github.io/learn-data-orchestration-with-phoebe/ ·
learn-rag https://phoebefu6.github.io/learn-rag-with-phoebe/ · learn-ai-infra https://phoebefu6.github.io/learn-ai-infra-with-phoebe/ ·
learn-claude https://phoebefu6.github.io/learn-claude-with-phoebe/ · Hub https://phoebefu6.github.io/learn-with-phoebe/

## Footer chains and session titles

Footer left: "Leader session N of 6 · learn-snowflake-with-phoebe · by Phoebe Fu &nbsp;·&nbsp; 📚 <a href="https://phoebefu6.github.io/learn-with-phoebe/">Learn with Phoebe ↗</a>" (Builder: "Builder session N of 8 · ...").
Footer right: "<a href="prev.html">← Prev: Title</a> &nbsp;·&nbsp; <a href="next.html">Next: Title →</a>"; leader 6 ends "<a href="../index.html">Course home</a>".

Leader chain: a1-what-snowflake-is-to-a-data-team.html "What Snowflake is to a data team" →
a2-warehouses-and-the-credit-bill.html "Warehouses and the credit bill" →
a3-roles-grants-and-who-sees-what.html "Roles, grants and who sees what" →
a4-protecting-the-data-you-keep.html "Protecting the data you keep" →
a5-sharing-without-copying.html "Sharing without copying" → a6-ai-on-governed-data.html "AI on governed data".
Builder chain: b1-your-trial-account-and-snowsight.html "Your trial account and Snowsight" →
b2-loading-data-with-stages-and-copy.html "Loading data with stages and COPY" →
b3-sizing-and-the-query-profile.html "Sizing and the query profile" →
b4-building-the-role-hierarchy.html "Building the role hierarchy" →
b5-streams-tasks-and-dynamic-tables.html "Streams, tasks and dynamic tables" →
b6-masking-row-access-and-recovery.html "Masking, row access and recovery" →
b7-snowpark-python-and-notebooks.html "Snowpark Python and Notebooks" →
b8-the-credits-and-roles-bench.html "The credits and roles bench".

## Before you report

For each page: grep it for "-", "-", "this course", "lottery", "Snowflake Intelligence" not inside
"(formerly Snowflake Intelligence)", "COF-C02", "20 seconds"; count `<details` vs `</details>`,
`<section` vs `</section>`, `<figure` vs `</figure>`, `<svg` vs `</svg>`, `<text` vs `</text>`,
`<div` vs `</div>`; check no #29B5E8 or #1A8CBF is a text `fill` in your figure `<style>`. Fix before
reporting.
