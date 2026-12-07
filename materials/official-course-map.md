# Official course map - learn-snowflake-with-phoebe ("Snowflake for Data & AI Teams")

Internal build document. Never link it from an audience page. Read 7 December 2026.
Evidence tiers: **S** = read at source this build (quote and URL in `materials/sources/*.md`), **R** = reported
(secondary source or paraphrase only; teach as "reported"), **D** = derived by our arithmetic or our engines,
**C** = constructed for teaching. Fast-moving areas (Cortex, Gen2 warehouses, Horizon, CoWork, Notebooks,
clean rooms): **re-verify the changelog before delivery.**

Deeper quotes with URLs: `materials/sources/billing.md`, `access.md`, `platform.md`, `pipelines-ai.md`.

## 0. The running case: Quillbank Outfitters (constructed)

Quillbank Outfitters is a **constructed** online outdoor-gear retailer (0 sibling uses, grep 2026-12-07). It moves
orders, inventory and clickstream into Snowflake, shares weekly sell-through with its suppliers, and has a small
AI team that wants product-review summaries. No real company data. Say "constructed" on every page that uses it.

- Account `quillbank` (one account; the organization is named once and never again).
- Databases `RAW`, `ANALYTICS`, `SHARED_SUPPLIERS`. Schemas `RAW.ORDERS`, `RAW.WEB`, `ANALYTICS.SALES`,
  `ANALYTICS.FINANCE` (a managed access schema, owned by SYSADMIN).
- Tables: `RAW.ORDERS.ORDERS`, `RAW.ORDERS.ORDER_LINES`, `RAW.ORDERS.CUSTOMERS` (has `EMAIL`, masked),
  `RAW.WEB.EVENTS` (VARIANT clickstream), `ANALYTICS.SALES.ORDERS`, `ANALYTICS.SALES.PRODUCTS`,
  `ANALYTICS.SALES.REVIEWS`, `ANALYTICS.FINANCE.ORDER_LINES`.
- Warehouses: `LOAD_WH` (XS), `TRANSFORM_WH` (M), `BI_WH` (S, multi-cluster 1 to 3), `DS_WH` (Snowpark-optimized
  by name; the minimum Snowpark-optimized size at the default MEMORY_16X is M, so a trial build uses an XS standard
  warehouse called DS_WH and says so).
- Roles: system ACCOUNTADMIN, SECURITYADMIN, USERADMIN, SYSADMIN, PUBLIC; custom LOADER, TRANSFORMER, ANALYST,
  FINANCE_ANALYST, DATA_SCIENTIST, SUPPLIER_SHARE_ADMIN; one database role `ANALYTICS.SALES_READER` (named once).
  Hierarchy: SYSADMIN holds LOADER, TRANSFORMER, DATA_SCIENTIST, FINANCE_ANALYST, SUPPLIER_SHARE_ADMIN;
  TRANSFORMER and DATA_SCIENTIST each hold ANALYST; DATA_SCIENTIST holds the database role.
- Users: `ava` (analyst, ANALYST), `ben` (engineer, LOADER + TRANSFORMER + SYSADMIN), `chen` (data scientist,
  DATA_SCIENTIST), `dee` (finance, FINANCE_ANALYST).
- Future grants: FG1 SELECT on future tables in schema ANALYTICS.SALES to ANALYST; FG2 SELECT on future tables in
  database ANALYTICS to FINANCE_ANALYST; FG3 SELECT on future tables in schema RAW.WEB to DATA_SCIENTIST (made after
  EVENTS existed). Full fixture: `materials/roles-fixture.json`.

## 1. Seams (teach only our side; link the sibling)

| Sibling (URL) | They own | We own |
|---|---|---|
| learn-aws https://phoebefu6.github.io/learn-aws-with-phoebe/ , learn-gcp https://phoebefu6.github.io/learn-gcp-with-phoebe/ , learn-azure https://phoebefu6.github.io/learn-azure-with-phoebe/ | the clouds, their IAM and storage | Snowflake; one line per cloud host; external stages and storage integrations named only |
| learn-databricks https://phoebefu6.github.io/learn-databricks-with-phoebe/ | lakehouse, Delta, Unity Catalog | one comparison card in a1 that teaches the disagreement |
| learn-data-warehouse https://phoebefu6.github.io/learn-data-warehouse-with-phoebe/ | dimensional modelling, star schemas, warehouse theory | Snowflake as the product only |
| learn-data-access-control https://phoebefu6.github.io/learn-data-access-control-with-phoebe/ | RBAC/ABAC/DAC in general | roles and grants as Snowflake implements them |
| learn-sql https://phoebefu6.github.io/learn-sql-with-phoebe/ | the SQL language | Snowflake-specific SQL (COPY, FLATTEN, AT/BEFORE, policies) |
| learn-analytics-engineering https://phoebefu6.github.io/learn-analytics-engineering-with-phoebe/ , learn-data-pipelines https://phoebefu6.github.io/learn-data-pipelines-with-phoebe/ , learn-data-orchestration https://phoebefu6.github.io/learn-data-orchestration-with-phoebe/ , learn-streaming-data https://phoebefu6.github.io/learn-streaming-data-with-phoebe/ , learn-data-engineering https://phoebefu6.github.io/learn-data-engineering-with-phoebe/ | pipeline design, dbt, orchestration, streaming | streams, tasks and dynamic tables as Snowflake features |
| learn-claude https://phoebefu6.github.io/learn-claude-with-phoebe/ , learn-ai-infra https://phoebefu6.github.io/learn-ai-infra-with-phoebe/ , learn-rag https://phoebefu6.github.io/learn-rag-with-phoebe/ | model serving, RAG design | Cortex as a platform feature only |

No learn-dbt course exists (checked 2026-12-07); dbt points at learn-analytics-engineering.

## 2. Platform facts (by session)

### a1 What Snowflake is to a data team
- Architecture "is a hybrid of traditional shared-disk and shared-nothing database architectures" (S, Key concepts
  and architecture). Three layers: database storage, compute (virtual warehouses; older material says "query
  processing"), cloud services (S; layer names read via summary, R for the exact heading text). "A virtual
  warehouse is a cluster of compute resources in Snowflake." (S). Data is held in a "compressed, columnar format"
  and "automatically divided into micro-partitions" (S). Cloud services include "Security, authentication, and
  access control", "Query parsing and optimization", "Metadata management" (S).
- Hosting: "A Snowflake account can be hosted on" AWS, Google Cloud or Microsoft Azure (S, Supported cloud
  platforms); "Snowflake provides one or more regions where the account is provisioned" (S). "One account sits in
  one cloud and one region" is our inference (D), not a sentence Snowflake wrote.
- Hierarchy: "The top-most container is the customer organization." Databases sit in the account; tables, views,
  stages, functions sit in a schema (S, Overview of Access Control).
- Editions (S, Snowflake editions): Standard, Enterprise, Business Critical ("formerly known as Enterprise for
  Sensitive Data (ESD)"), Virtual Private Snowflake. Enterprise adds: multi-cluster warehouses, up to 90 days Time
  Travel, masking (column-level security), row access policies, search optimization, materialized views, query
  acceleration. Business Critical adds Tri-Secret Secure, private connectivity, PHI support (as worded: "Support for
  PHI data (in accordance with HIPAA and HITRUST CSF regulations)"), failover. Never write "compliant".
- Databricks card: teach the disagreement, no winner. Snowflake's own framing: separated storage and compute in a
  managed service (S, architecture page). Databricks framing (lakehouse on open formats) belongs to
  learn-databricks; both now read open table formats (Snowflake: Iceberg named only). C: the comparison is ours.

### a2 Warehouses and the credit bill
- Gen1 credits per hour: XS 1, S 2, M 4, L 8, XL 16, 2XL 32, 3XL 64, 4XL 128, 5XL 256, 6XL 512 (S, Overview of
  warehouses + Consumption Table 1(a)). Each size doubles.
- "per-second billing (with a 60-second minimum each time the warehouse starts)" (S). "Each time a warehouse is
  started or resumed, the warehouse is billed for 1 minute's worth of usage" (S). Warehouse considerations: "If a
  warehouse runs for 61 seconds, shuts down, and then restarts and runs for less than 60 seconds, it is billed for
  121 seconds (60 + 1 + 60)." (S). Resize up: 1 minute of the ADDITIONAL credits only; "resizing from Small to
  Medium results in billing charges for 1 minute's worth of 2 additional credits" (S).
- Auto-suspend default in SQL: "600 (the warehouse suspends automatically after 10 minutes of inactivity)" (S,
  CREATE WAREHOUSE); "The background process that suspends a warehouse runs approximately every 30 seconds" (S);
  "Setting a 0 or NULL value means the warehouse never suspends." (S). Recommendation: "a low value (for example,
  5 or 10 minutes or less)" (S). Suspending drops the warehouse cache (S). Snowsight default: could not read.
- Gen2: "If you create a standard warehouse without specifying the GENERATION clause, Snowflake defaults to
  GENERATION = '2' (Gen2), unless Gen2 isn't available in your region." (S, Gen2 page + CREATE WAREHOUSE). The
  Overview page still says Gen2 is not the default: CONFLICT, teach the Gen2 page and flag the stale sentence.
  Gen2 rates (Consumption Table 1(b), S): AWS and GCP 1.35 x Gen1 (XS 1.35 ... 4XL 172.8), Azure 1.25 x; no 5XL or
  6XL. Gen2 speed: no single published factor; never quote one. Re-verify before delivery.
- Multi-cluster (Enterprise, S): max clusters by size (XS/S/M 300 ... 4XL 10). Maximized = min equals max;
  Auto-scale = different values. Billing: rate x running clusters (S, footnote 2); "a Medium-size multi-cluster
  warehouse with 3 clusters is 12 credits" per hour max (S). Standard policy "Prevents/minimizes queuing by
  favoring starting additional clusters over conserving credits"; starts a cluster "When a query is queued" (S).
  Economy starts one "Only if the system estimates there's enough query load to keep the cluster busy for at
  least 6 minutes" and marks a cluster for shutdown with "less than 6 minutes of work left" (S). The old "20
  seconds / 2 to 3 checks / 5 to 6 checks" wording is GONE from the page: never teach it. "Legacy has been removed."
- Scale up vs out: "warehouse resizing is not intended for handling concurrency issues" (S). MAX_CONCURRENCY_LEVEL
  default 8 (S, Parameters page, read 7 December 2026 by the course lead).
- Cloud services: "charged only if the daily consumption of cloud services exceeds 10% of the daily usage of
  virtual warehouses", calculated daily in UTC; serverless does not count toward the 10% (S). Worked doc table:
  Nov 1-4 compute 400, cloud services 48, adjustment -35, billed 413 (S). 4.4 credits per hour of cloud services (S,
  Consumption Table).
- Storage and transfer: storage billed monthly on "the average number of on-disk bytes stored each day" (S); 23
  USD per TB per month on demand, AWS US East (S, Table 3(a)); "Data transfers within the same region are free"
  (S); egress AWS US East: 20 USD/TB to another region same cloud, 90 USD/TB to another cloud or the internet (S).
- Resource monitors "work for warehouses only" (S); "Only users with the ACCOUNTADMIN role can create a resource
  monitor" (S); actions Notify, Suspend, Suspend Immediately (S); limits ignore the cloud services adjustment (S).
  Budgets: monthly spending limit "used for alerting and notification purposes only" (S); cover serverless and AI.
- Price snapshot: on-demand per credit, AWS US East (Northern Virginia), Consumption Table effective 3 December
  2026: Standard 2.00, Enterprise 3.00, Business Critical 4.00, VPS 6.00 USD (S; pricing web page itself returned
  403, could not read). `materials/credit-prices-2026-12-07.json`. Always "re-verify before delivery".

### a3 Roles, grants and who sees what
- See `materials/sources/access.md` sections 1-13 and the resolver rules (S unless marked). Key lines:
  privileges of a role "are inherited by any roles above that role in the hierarchy" (S); PUBLIC granted to every
  user and role (S); ACCOUNTADMIN "encapsulates the SYSADMIN and SECURITYADMIN" roles and "is not a superuser
  role" (S); SECURITYADMIN holds MANAGE GRANTS, USERADMIN holds CREATE USER and CREATE ROLE (S); recommended:
  custom roles rolled up to SYSADMIN; ACCOUNTADMIN for a limited number of people, at least two, with MFA, never a
  default role, not used to create objects (S).
- Schema objects need "USAGE or any other privilege on the container database and schema" (S, current wording).
- Created objects are owned by "the currently active primary role" (S).

### a4 Protecting the data you keep
- Time Travel default 1 day (S); Enterprise and higher: permanent objects "any value from 0 up to 90 days" (S);
  Standard max 1 day; transient and temporary 0 or 1 day (S). AT | BEFORE with TIMESTAMP, OFFSET, STATEMENT (S).
  UNDROP for tables, schemas, databases (S; accounts, external volumes and tags also listed, R).
- Fail-safe: "(non-configurable) 7-day period" after Time Travel (S); "not provided as a means for accessing
  historical data" (S); recovery only through Snowflake Support, billed as serverless compute (S). Transient and
  temporary tables have no Fail-safe (S). Time Travel and Fail-safe storage is billed per 24-hour period; full
  copies only when tables are dropped or truncated (S).
- Zero-copy clone: "zero-copy clones of databases, schemas, and tables" (S); "A clone is writable and is
  independent of its source." (S); no storage until changed, changes create micro-partitions "owned exclusively
  by the clone" (S). A cloned container does not inherit grants on the source container; child objects keep theirs
  (S/R). Never quote "does not copy data" (not found verbatim).
- Masking: "Dynamic Data Masking is a Column-level Security feature that uses masking policies" (S), Enterprise
  (S). Doc example uses CURRENT_ROLE() IN ('ANALYST') (S). CURRENT_ROLE sees the primary role only;
  IS_ROLE_IN_SESSION also sees inherited and secondary roles (S, access.md F13).
- Row access policies: "a schema-level object that determines whether a given row ... can be viewed" (S),
  Enterprise (S), mapping-table pattern (S). Tags on all editions; tag-based masking and propagation Enterprise
  (R/S). Horizon: now titled "Snowflake Horizon Catalog", "the agentic catalog for all your data" (S); no rename
  date stated. Re-verify before delivery.

### a5 Sharing without copying
- "With Secure Data Sharing, no actual data is copied or transferred between accounts." (S). "The only charges to
  consumers are for the compute resources" (S); provider pays storage is implied, R. Shares are named objects (S);
  grant via a database role or directly (S). "A direct share works only with accounts in the same region." (S).
  Other regions: listings with auto-fulfillment, which incurs compute, storage and transfer costs for the provider
  (S), or replication (S). Reader accounts: "owned and paid for by your provider account" (S); "can only consume
  data from the provider account that created it" (S). Listings: private (specific consumers) or public on the
  Snowflake Marketplace (S). Data Clean Rooms: Generally Available, collaborations (S); "Data Providers must use
  Snowflake Enterprise Edition" (S); not in trial accounts (R); legacy clean rooms carry an end-of-life notice,
  date not read (R).

### a6 AI on governed data
- Cortex AI Functions (current page name; formerly "Cortex AISQL"): AI_COMPLETE, AI_CLASSIFY, AI_FILTER, AI_AGG,
  AI_SUMMARIZE_AGG, AI_SENTIMENT, AI_EXTRACT, AI_TRANSLATE, AI_EMBED (S). Legacy SNOWFLAKE.CORTEX.COMPLETE etc.:
  "This legacy function will be deprecated by the end of 2026." and "For new use cases, start with AI_COMPLETE" (S).
- Billing "based on the number of tokens processed" (S), in AI Credits per million tokens (Consumption Table 6(a),
  S); AI Credit on demand 2.00 USD global, 2.20 regional (S). CORTEX_USER and USE AI FUNCTIONS granted to PUBLIC by
  default (S). Cross-region inference: account parameter, ACCOUNTADMIN only (S).
- Cortex Search: "low-latency, high-quality "fuzzy" search", "hybrid (vector and keyword)" (S). Cortex Analyst:
  natural-language questions "without writing SQL", over semantic views (S). Snowflake Intelligence is now
  **Snowflake CoWork**: docs page at the old URL reads "Snowflake CoWork is a ready-to-use agentic application"
  (S); rename at Summit June 2026 (R). Re-verify the changelog before delivery.
- Trial: "AI features are disabled by default on self-service trial accounts until you add a credit card" (S).

### b1 Your trial account and Snowsight
- "all you need is a valid email address; no payment information" (S); choose "cloud platform, region, and
  Snowflake Edition" at sign-up (S); "30 days (from the sign-up date) or until you've depleted your free usage
  balance, whichever occurs first" (S); end: account suspended, unused balance expires (S). Balance: signup site
  "includes $400 worth of free usage" (S, signup page JS bundle; campaign variants exist). Edition picker marks
  "Enterprise (Most popular)" (S). Not on trials: external network access, hybrid tables, outbound private
  connectivity, Openflow, Duo MFA (S). Trial tip: "a short auto-suspend time period (e.g. 5 minutes or less)" (S).
- Budget derivation (D, `buildalong/outputs/b1_budget.txt`): 400 / 3.00 = 133.3 credits on Enterprise AWS US East.

### b2 Loading data with stages and COPY
- Stages: user (@~), table (@%table), named internal, named external (S). PUT needs an internal stage (S). File
  formats CSV, JSON, AVRO, ORC, PARQUET, XML (S). ON_ERROR: "For bulk loading, the default value is
  ABORT_STATEMENT"; Snowpipe default SKIP_FILE (S). VALIDATION_MODE RETURN_ERRORS / RETURN_n_ROWS (S, see
  pipelines-ai.md). Load metadata 64 days for COPY (see pipelines-ai.md section 1), 14 days per pipe (S). Files
  "roughly 100-250 MB (or larger) in size compressed" (S). Snowpipe "continuously loads", serverless, billed "a
  fixed number of credits for each GB", "no per-file charge"; 0.0037 credits per GB (Consumption Table 5, S).
- VARIANT max "128 MB of uncompressed data" (S; older material says 16 MB). Colon path, :: cast, PARSE_JSON,
  FLATTEN "Flattens (explodes) compound values into multiple rows" (S).
- Local run (D, DuckDB 2.0.1, LABELLED "DuckDB locally, not Snowflake"): `buildalong/b2_flatten.py`.

### b3 Sizing and the query profile
- Query profile operator nodes; "Partitions total" vs scanned, "If the former is a small fraction of the latter,
  pruning is efficient" (S). Result cache "expires after 24 hours" (extendable to 31 days), exact query match and
  unchanged data (S). Warehouse cache "dropped when the warehouse is suspended" (S). Micro-partitions "between 50
  MB and 500 MB of uncompressed data" (S). Clustering depth: smaller is better (S). Automatic Clustering
  "consumes Snowflake credits, but does not require you to provide a virtual warehouse" (S). Search optimization:
  point lookups, Enterprise, maintenance cost (S). Sizing experiments: queries "that you know will typically
  complete within 5 to 10 minutes (or less)" (S).
- Local run (D): `buildalong/b3_sizing.py` = the bench size sweep.

### b4 Building the role hierarchy
- Rules as a3 plus: secondary roles "Authorization to execute CREATE <object> statements comes from the primary
  role only." (S); DEFAULT_SECONDARY_ROLES defaults to ('ALL') since bundle 2024_08, generally enabled March 2025
  (S); USE SECONDARY ROLES ALL | NONE | list (S). Future grants: schema-level "take precedence over the database
  level grants, and the database level grants are ignored" (S); future grants reach only new objects; existing
  need GRANT ... ON ALL (S); MANAGE GRANTS to define future grants in a database (S). Managed access: "object
  owners lose the ability to make grant decisions" (S). Database roles "cannot be activated directly in a session"
  (S); GRANT DATABASE ROLE now lists a user as grantee (S) - open conflict, do not teach either way beyond "through
  an account role". Pending BCR-2438 (privileges granted directly to users) disabled by default (R).
- Local run (D): `buildalong/b4_roles.py`.

### b5 Streams, tasks and dynamic tables
- Streams record DML changes; append-only streams; stale when the offset falls outside retention (S). Tasks start
  suspended, ALTER TASK ... RESUME (S); task graphs (DAG), root task, max 1000 tasks (S); serverless tasks
  multiplier 0.9 (S). Dynamic tables: "materializes the results of a SELECT query and keeps them up to date";
  "Target lag tells Snowflake how fresh the data must be"; refresh modes INCREMENTAL, FULL, AUTO; warehouse runs
  each refresh; "Virtual warehouse compute is the primary cost" (S).
- Local run (D): `buildalong/b5_pipeline_cost.py` (refresh cadence cost on the engine).

### b6 Masking, row access and recovery
- As a4 (masking, row access, Time Travel, UNDROP, clone). Shown-only in the trial worksheet (the trial picks an
  edition; masking and row access need Enterprise, so pick Enterprise at sign-up). No local run: nothing honest
  runs locally here.

### b7 Snowpark Python and Notebooks
- DataFrame "evaluated lazily"; an action "sends the corresponding SQL statement to the server" (S). Local testing
  framework "is an emulator that allows you to create and operate on Snowpark Python DataFrames locally" (S).
  snowflake-snowpark-python 1.59.0 (1 December 2026), Python >=3.10,<3.15 (S, PyPI). Notebooks: warehouse runtime
  and container runtime (S); "The original Snowflake Notebooks have been renamed to Legacy Notebooks"; Notebooks in
  Workspaces is the successor (S). Snowpark-optimized: 16x memory per node default, recommended for large memory
  (S); MEMORY_16X minimum size M, 6 credits per hour at M (S, Table 1(c)).
- Local run (D, really run): `buildalong/b7_snowpark_local.py` in local testing mode, Python 3.11.11.

### b8 The credits and roles bench (capstone)
- Capstone: AI_SUMMARIZE_AGG over REVIEWS grouped by product (shown; AI needs a card on file in a trial) into SHARED_SUPPLIERS.WEEKLY.REVIEW_SUMMARY, a secure view over it, and a share SUPPLIER_REVIEWS (shown). AI_SUMMARIZE_AGG quote S (Cortex AI Functions page).

## 3. SnowPro Core (current exam)
- COF-C03 is live: 100 questions, 115 minutes, pass 750 on 0-1000, 175 USD (140 USD in India) (S). COF-C02 page
  returns 404 (S, absence); C02 retirement 14 May 2026 and C03 launch 16 February 2026 are R (third-party only).
- Domains (COF-C03, S) and where the sessions map: 1.0 AI Data Cloud Features and Architecture 31% (a1, a2, a6,
  b1, b7); 2.0 Account Management and Data Governance 20% (a3, a4, b4, b6, resource monitors in a2); 3.0 Data
  Loading, Unloading, and Connectivity 18% (b2, b5); 4.0 Performance Optimization, Querying, and Transformation 21%
  (b3, b5, a2 sizing); 5.0 Data Collaboration 10% (a5, b8).
- Hands-On Essentials (free, Snowflake University) badges: 1 Data Warehousing, 2 Collab, Marketplace & Cost
  Estimation, 3 Data Application Builders, 4 Data Lake, 5 Data Engineering, 6 Data Science (S). Optional
  self-study; certificates stay official.

## 4. Palette (Phoebe approved #29B5E8, 2026-12-07)
- Sky #29B5E8 is the masthead band (ink text 6.87:1), chips, figure fills; never white text on it (2.37:1).
- --indigo #11567F (Snowflake navy): white 7.89:1. --indigo-deep #0A3A57 text. --indigo-mid #1A8CBF strokes only.
  Warm #FF9F36 fill with ink (7.96:1), warm text #8A4500 (7.16:1). Ink #10222E, muted #4B5E6B, faint #B9C9D3,
  hairline #E2EBF0, tint #EAF7FD, sky wash #DDF3FC, warm tint #FFF2E3.
- CIEDE2000 (`materials/palette_check.py`): --indigo vs learn-azure #0078D4 14.6, learn-gcp #1A73E8 15.5, learn-sql
  #0F80CC 16.4; nearest in the estate learn-tech-project-pmo #14507D 2.8 (navy space is saturated: grid search
  found no deep blue in the sky family clearing 10 against all 220 siblings, best 6.6). #29B5E8 nearest
  learn-ai-coding #0891B2 12.1. The sky masthead carries the identity.

## 5. Bench canon (python and node agree, `materials/compare-canon.py`, exit 0; planted 0.1% fault exit 1)

### Credits meter (constructed Quillbank day: 2,130 queries; Enterprise AWS US East 3.00 USD per credit)
| Rung | Credits | USD | Idle share | BI wait avg / max | Batch runtime |
|---|---|---|---|---|---|
| one600 one XS, auto-suspend 600 | 16.972 | 50.92 | 52.0% | 928.4 s / 2582 s | 5786 s |
| one60 same, auto-suspend 60 | 13.073 | 39.22 | 37.7% | 928.4 s / 2582 s | 5786 s |
| batchM batch on TRANSFORM_WH M | 13.440 | 40.32 | 37.3% | 928.4 s / 2582 s | 1669 s |
| biMulti BI_WH S multi-cluster 1-3 Standard | 25.679 | 77.04 | 56.6% | 0.0 s / 0 s | 1669 s |
| biEco same, Economy | 24.297 | 72.89 | 57.9% | 11.8 s / 43 s | 1669 s |
| never (anti-lever) auto-suspend 0 | 145.386 | 436.16 | 92.3% | 0.0 s / 0 s | 1669 s |
| x4 (anti-lever) TRANSFORM_WH 4XL | 37.874 | 113.62 | 43.8% | 0.0 s / 0 s | 337 s |

Cloud services used 1.316 credits on every rung; billed 0.010 on one60 only (its 10% line is 1.306), 0 elsewhere.
Per warehouse: biMulti LOAD_WH 1.268, TRANSFORM_WH 1.921, BI_WH 22.490 (154 starts, peak 3 clusters); biEco BI_WH
21.108 (peak 2); never LOAD_WH 23.745, TRANSFORM_WH 88.000, BI_WH 33.641; x4 TRANSFORM_WH 14.116.
Break buttons: bill per hour changes 7 of 7 rungs (one600 +19.028, one60 +74.927, batchM +79.560, biMulti +334.321,
biEco +343.703, never +2.614, x4 +446.126); ignore the 60 s minimum changes 1 of 7 (biEco -0.002: with
auto-suspend of 60 s or more every run is already 60 s long, so the minimum bites only on Economy's quick
shutdowns); ignore the cloud services 10% rule changes 7 of 7 (+1.316 each, one60 +1.306).
Size sweep (batch alone, auto-suspend 60): XS 5786 s 1.624 cr; S 3045 s 1.725; M 1669 s 1.921; L 983 s 2.318;
XL 639 s 3.107; 2XL 466 s 4.676; 3XL 382 s 7.858; 4XL 337 s 14.116.
Builder-session budgets (XS unless named, auto-suspend 60): b1 0.266, b2 0.344, b3 0.489 (XS 0.229 + S 0.107 + M
0.153), b4 0.141, b5 0.344, b6 0.198, b7 0.178, b8 0.163; all eight 2.122 credits = 6.37 USD (D).
b5 cadence (XS, 8 s refresh, a day): every 1 min 23.992 cr (86.7% idle), 5 min 5.440, 15 min 1.813, 60 min 0.453.

### Role and grant resolver (38 cases, 17 allow)
Correct rules 38/38. Break "ignore inheritance" 33/38 (fails c27 c28 c31 c32 c33); "skip the USAGE chain" 36/38
(c10 c35); "let secondary roles create objects" 36/38 (c21 c29). Anti-lever "grant ACCOUNTADMIN to ava": c03 deny ->
allow; ava's privileges on objects 7 -> 45; flips 7 of her 10 cases (c03 c04 c05 c07 c08 c09 c10); c06 (CREATE
TABLE) stays denied because CREATE uses the primary role only.

### Modelled (labelled on the widget)
8 queries per cluster without slowdown (MAX_CONCURRENCY_LEVEL default 8 is documented, the no-slowdown is ours);
runtime = serial share + parallel share / 2^size step; instant cluster start; Standard idle-extra-cluster shutdown
after 120 s; exact suspension at the auto-suspend mark; Gen2 speed not modelled.

## 6. Build-alongs really run vs shown
Really run (outputs pinned in `materials/buildalong/outputs/`): b1_budget (Python 3.11.11, engine twin),
b2_flatten (DuckDB 2.0.1, "DuckDB locally, not Snowflake"), b3_sizing, b4_roles, b5_pipeline_cost (engine twins),
b7_snowpark_local (snowflake-snowpark-python 1.59.0 local testing). Everything that needs Snowflake is a prompt-box
"shown, run it in your trial worksheet" with outputs "expected, your numbers will differ" and no invented values.

## 7. Not covered (honest list)
Snowpark Container Services, Native Apps, Iceberg tables beyond a name, hybrid tables / Unistore, Openflow,
networking and PrivateLink, replication and failover beyond a name, SnowPro Advanced exams, dbt on Snowflake in
depth, Streamlit in Snowflake beyond a name, Adaptive and Interactive warehouses beyond a name, Snowflake CoCo.

## 8. Citation appendix (form: "Page title, docs.snowflake.com, read 7 December 2026")
Key concepts and architecture; Supported cloud platforms; Snowflake editions; Overview of warehouses; Snowflake
generation 2 standard warehouses; Snowpark-optimized warehouses; Multi-cluster warehouses; Warehouse
considerations; CREATE WAREHOUSE; Parameters (MAX_CONCURRENCY_LEVEL); Understanding compute cost; Understanding
overall cost; Understanding storage cost; Understanding data transfer cost; Working with resource monitors; Monitor
credit usage with budgets; Trial accounts; Overview of Access Control; Access control privileges; Secondary roles
(USE SECONDARY ROLES); Future grants (GRANT ... ON FUTURE); Managed access schemas; Database roles; Understanding &
using Time Travel; Understanding and viewing Fail-safe; Working with Temporary and Transient Tables; Storage costs
for Time Travel and Fail-safe; CREATE ... CLONE; Cloning considerations; Understanding Dynamic Data Masking; Using
Dynamic Data Masking; Understanding row access policies; Introduction to object tagging; Snowflake Horizon Catalog;
About Secure Data Sharing; Create and manage reader accounts; About listings; Auto-fulfillment for listings;
Overview of Snowflake Data Clean Rooms; Overview of data loading; COPY INTO <table>; Preparing your data files;
Snowpipe introduction; Snowpipe costs; Semi-structured data types; Querying semi-structured data; FLATTEN;
Introduction to streams; Introduction to tasks; Task graphs; Dynamic tables; Dynamic table costs; Monitor query
activity with Query Profile; Using persisted query results; Optimizing the warehouse cache; Micro-partitions and data
clustering; Automatic Clustering; Search optimization service; Working with DataFrames in Snowpark Python; Local
testing framework; Snowflake Notebooks; Cortex AI Functions; COMPLETE (SNOWFLAKE.CORTEX); Cost considerations for AI
Functions; Privileges and model access; Cross-region inference; Cortex Search; Cortex Analyst; Snowflake CoWork
(formerly Snowflake Intelligence). Also: Snowflake Service Consumption Table (PDF, effective 3 December 2026),
snowflake.com, read 7 December 2026; signup.snowflake.com, read 7 December 2026; SnowPro Core Certification
(COF-C03) and Hands-On Essentials Track, learn.snowflake.com, read 7 December 2026; snowflake-snowpark-python,
pypi.org, read 7 December 2026.
