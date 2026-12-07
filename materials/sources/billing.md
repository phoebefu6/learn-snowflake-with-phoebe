# Billing, warehouses, editions, trial and SnowPro Core - source notes

Retrieved 7 December 2026. Tier S = read at source (page text, PDF text, or the page's own data file). Tier R = reported (seen only in search results or a secondary site).
Raw page text was pulled with curl and parsed locally, so quotes are verbatim except that curly quotes and dashes are replaced with plain ASCII.

---

## 1. Overview of warehouses

Page: "Overview of warehouses" - https://docs.snowflake.com/en/user-guide/warehouses-overview - read 7 December 2026

| Size | Credits / hour (Gen1) | Credits / second (Gen1) |
|---|---|---|
| X-Small | 1 | 0.0003 |
| Small | 2 | 0.0006 |
| Medium | 4 | 0.0011 |
| Large | 8 | 0.0022 |
| X-Large | 16 | 0.0044 |
| 2X-Large | 32 | 0.0089 |
| 3X-Large | 64 | 0.0178 |
| 4X-Large | 128 | 0.0356 |
| 5X-Large | 256 | 0.0711 |
| 6X-Large | 512 | 0.1422 |

Tier S (table read in page text; column headers say "Credits / hour (Gen1 warehouses)").

- "The numbers in the preceding table refer to the first generation (Gen1) of Snowflake standard warehouses." - S
- X-Small note: "Default size for warehouses created in Snowsight and using CREATE WAREHOUSE." - S
- 5X/6X note: "Generally available in Amazon Web Services (AWS) and Microsoft Azure regions, and in preview in US Government regions." - S
- Billing: "Snowflake utilizes per-second billing (with a 60-second minimum each time the warehouse starts) so warehouses are billed only for the credits they actually consume." - S
- Billing totals table (Gen1, rounded to 1/1000 credit): 0-60 seconds = 0.017 (XS), 0.267 (XL), 4.268 (5XL); 61 seconds = 0.017 / 0.271 / 4.336; 2 minutes = 0.033 / 0.533 / 8.532; 10 minutes = 0.167 / 2.667 / 42.668; 1 hour = 1.000 / 16.000 / 256.000 - S
- Multi-cluster note: "if a 3X-Large multi-cluster warehouse runs 1 cluster for one full hour and then runs 2 clusters for the next full hour, the total number of credits billed would be 192" - S
- Resize: "They can also be resized at any time, even while running" - S
- Resize effect on queries: "The additional resources do not impact any queries that are already running, but once they are fully provisioned they become available for use by any queries that are queued or newly submitted." - S
- Auto-suspend: "By default, auto-suspend is enabled. Snowflake automatically suspends the warehouse if it is inactive for the specified period of time." - S
- Auto-resume: "By default, auto-resume is enabled. Snowflake automatically resumes the warehouse when any statement that requires a warehouse is submitted and the warehouse is the current warehouse for the session." - S
- Multi-cluster: "Auto-suspend only occurs when the minimum number of clusters is running and there is no activity for the specified period of time." / "Auto-resume only applies when the entire warehouse is suspended (i.e. no clusters are running)." - S
- Gen2 note on this page: "Gen2 warehouses aren't yet available for all cloud service providers or for all regions, and currently are not the default when you create a standard warehouse." - S. CONFLICT: the Gen2 page and CREATE WAREHOUSE reference both say the default is now GENERATION = '2' (see section 2). Treat this overview sentence as stale.

### The 60-second rule, exact wording (compute cost page)

Page: "Understanding compute cost" - https://docs.snowflake.com/en/user-guide/cost-understanding-compute - read 7 December 2026

- "Each time a warehouse is started or resumed, the warehouse is billed for 1 minute's worth of usage based on the hourly rate in the Snowflake Service Consumption Table." - S
- "credits are billed per-second, with a 60-second (1-minute) minimum" - S
- Resize up: "Each time a warehouse is resized to a larger size, the warehouse is billed for 1 minute's worth of usage; however, the number of credits billed are only for the additional compute resources that are provisioned." - S
- Worked example: "resizing from Small to Medium results in billing charges for 1 minute's worth of 2 additional credits." - S
- "After 1 minute, all subsequent billing is per-second as long as the warehouse runs continuously." - S
- "Suspending and then resuming a warehouse within the first minute results in multiple charges because the 1-minute minimum starts over each time a warehouse is resumed." - S
- 5XL/6XL downsize: "results in a brief period during which the warehouse is billed for both the new compute resources and the old resources while the old resources are quiesced." - S
- "When a warehouse is suspended, it does not use any credits." - S

### AUTO_SUSPEND and AUTO_RESUME defaults (SQL)

Page: "CREATE WAREHOUSE" - https://docs.snowflake.com/en/sql-reference/sql/create-warehouse - read 7 December 2026

- "Default : 600 (the warehouse suspends automatically after 10 minutes of inactivity)" - S
- "The background process that suspends a warehouse runs approximately every 30 seconds" - S
- "Setting a 0 or NULL value means the warehouse never suspends." - S
- AUTO_RESUME: "TRUE : The warehouse resumes when a new query is submitted." - S (default TRUE per overview page above)
- WAREHOUSE_SIZE: "Default : XSMALL" and "The default size for Snowpark-optimized warehouses is MEDIUM." - S
- "X5LARGE and X6LARGE sizes aren't supported for standard warehouses that use generation 2 ( GENERATION = '2' )." - S
- WAREHOUSE_TYPE valid values: "STANDARD | 'SNOWPARK-OPTIMIZED' | ADAPTIVE" - S
- Snowsight default auto-suspend value: not stated on any page read. See "Could not read".

---

## 2. Snowflake generation 2 standard warehouses

Page: "Snowflake generation 2 standard warehouses" - https://docs.snowflake.com/en/user-guide/warehouses-gen2 - read 7 December 2026

- What: "Generation 2 Standard Warehouse (Gen2) is an updated version (the "next generation") of the current standard virtual warehouse in Snowflake" - S
- "Gen2 is built on top of faster underlying hardware and intelligent software optimizations, such as enhancements to delete, update, and merge operations, and table scan operations." - S
- Default: "If you create a standard warehouse without specifying the GENERATION clause, Snowflake defaults to GENERATION = '2' (Gen2), unless Gen2 isn't available in your region." - S
- CREATE WAREHOUSE reference agrees: "Default : '2' (generation 2 compute resources)" - S (https://docs.snowflake.com/en/sql-reference/sql/create-warehouse)
- Clauses: GENERATION = '1' / '2' ("recommended"), or RESOURCE_CONSTRAINT = STANDARD_GEN_1 / STANDARD_GEN_2 - S
- "STANDARD_GEN_1 provides the same memory capacity for standard warehouses as MEMORY_1X does for Snowpark-optimized warehouses." - S
- Snowsight: "the GENERATION clause and the STANDARD_GEN_1 and STANDARD_GEN_2 values aren't available in Snowsight. You must specify them with SQL commands." - S
- Sizes: "Generation 2 standard warehouses aren't available for warehouse sizes X5LARGE and X6LARGE." - S
- Availability: "available for the Amazon Web Services (AWS), Microsoft Azure, and Google Cloud Platform (GCP) cloud service providers" - S
- Not available in: AWS EU (Zurich), AWS Africa (Cape Town), GCP Middle East Central2 (Dammam), Azure US Gov Virginia (FedRAMP High Plus), Azure US Gov Virginia - S
- Conversion cost: "While the existing queries are running, you are charged for both sets of compute resources." - S
- QAS: "When you create a new Gen2 standard warehouse, Snowflake enables the Query Acceleration Service (QAS) by default." Default QUERY_ACCELERATION_MAX_SCALE_FACTOR "is 8" - S
- Billing on this page: "For information about credit consumption for Gen2 standard warehouses, see the Snowflake Service Consumption Table." - S
- Gen2 credit rates: see section 8, Table 1(b). AWS and GCP 1.35x Gen1, Azure 1.25x Gen1 (my arithmetic on the table values).

---

## 3. Snowpark-optimized warehouses

Page: "Snowpark-optimized warehouses" - https://docs.snowflake.com/en/user-guide/warehouses-snowpark-optimized - read 7 December 2026

- "The default configuration for a Snowpark-optimized warehouse provides 16x memory per node compared to a standard warehouse." - S
- RESOURCE_CONSTRAINT options table - S:

| Memory (up to) | CPU | RESOURCE_CONSTRAINT | Minimum size |
|---|---|---|---|
| 16GB | Default or x86 | MEMORY_1X, MEMORY_1X_x86 | XSMALL |
| 256GB | Default or x86 | MEMORY_16X, MEMORY_16X_x86 | M |
| 1TB | Default or x86 | MEMORY_64X, MEMORY_64X_x86 | L |

- "The default resource constraint is MEMORY_16X." - S
- "The 1 TB resource constraints (MEMORY_64X and MEMORY_64X_x86) are available as a preview feature." and "available only on the Amazon Web Services (AWS) cloud platform." - S
- "Initial creation and resumption of a Snowpark-optimized virtual warehouse might take longer than standard warehouses." - S
- From CREATE WAREHOUSE: "X5LARGE and X6LARGE sizes for Snowpark-optimized warehouses are only supported with the MEMORY_16X resource constraint." - S
- Credit rates: not on this page; see section 8, Table 1(c).

---

## 4. Multi-cluster warehouses

Page: "Multi-cluster warehouses" - https://docs.snowflake.com/en/user-guide/warehouses-multicluster - read 7 December 2026

- Edition: page banner "Enterprise Edition Feature" - S
- Max clusters by size ("Allowed maximum cluster count"): XSMALL 300, SMALL 300, MEDIUM 300, LARGE 160, XLARGE 80, 2XLARGE 40, 3XLARGE 20, 4XLARGE 10, 5XLARGE 10, 6XLARGE 10 - S
- Maximized: "This mode is enabled by specifying the same value for both maximum and minimum number of clusters" - S
- Auto-scale: "This mode is enabled by specifying different values for maximum and minimum number of clusters." - S
- Credits: "the maximum number of credits consumed per hour for a Medium-size multi-cluster warehouse with 3 clusters is 12 credits." - S
- Worked examples (Medium, 3 clusters): Example 1 Maximized 2 hours = 24 credits; Example 2 Auto-scale 2 hours = 14; Example 3 Auto-scale 3 hours = 20; Example 4 Auto-scale 3 hours with resize Medium to Large = 34 - S (all four tables read in raw page text)
- Consumption Table footnote 2: "The rate of Platform Credits charged for a multi-cluster Virtual Warehouse is calculated by multiplying the rate for the size of the Virtual Warehouse and the number of running clusters." - S (PDF, section 8)

### Scaling policies (current wording, verbatim from the policy table)

- Standard (default) purpose: "Prevents/minimizes queuing by favoring starting additional clusters over conserving credits." - S
- Standard start: "When a query is queued, or if Snowflake estimates the currently running clusters don't have enough resources to handle any additional queries, Snowflake increases the number of clusters in the warehouse." - S
- Standard start count: "For warehouses with a MAX_CLUSTER_COUNT of 10 or less, Snowflake starts one additional cluster." / greater than 10: "Snowflake starts multiple clusters at once" - S
- Standard shutdown: "After a sustained period of low load, Snowflake shuts down one or more of the least-loaded clusters when the queries running on them finish." - S
- Economy purpose: "Conserves credits by favoring keeping running clusters fully-loaded rather than starting additional clusters, which may result in queries being queued" - S
- Economy start: "Only if the system estimates there's enough query load to keep the cluster busy for at least 6 minutes." - S
- Economy shutdown: "Snowflake marks the least-loaded cluster for shutdown if it estimates the cluster has less than 6 minutes of work left to do." - S
- Both: "When the cluster count is 10 or less, Snowflake shuts down the idle clusters one at a time." - S
- Legacy: "A third scaling policy, Legacy, was formerly provided for backward compatibility. Legacy has been removed." - S
- Interactive warehouses: "Interactive warehouses support standard scaling policy only." - S
- IMPORTANT: the older wording (Standard: successive clusters wait 20 seconds; shut down after 2 to 3 consecutive checks at 1-minute intervals; Economy: 5 to 6 consecutive checks) is NOT on the page any more. I searched the raw text for "20 seconds", "consecutive" and "checks": no match. Do not teach those numbers as current.

---

## 5. Warehouse considerations

Page: "Warehouse considerations" - https://docs.snowflake.com/en/user-guide/warehouses-considerations - read 7 December 2026

- "Don't focus on warehouse size. Snowflake utilizes per-second billing, so you can run larger warehouses (Large, X-Large, 2X-Large, etc.) and simply suspend them when not in use." - S
- "The minimum billing charge for provisioning compute resources is 1 minute (i.e. 60 seconds)." - S
- "If a warehouse runs for 30 to 60 seconds, it is billed for 60 seconds." / "If a warehouse runs for 61 seconds, it is billed for only 61 seconds." - S
- "If a warehouse runs for 61 seconds, shuts down, and then restarts and runs for less than 60 seconds, it is billed for 121 seconds (60 + 1 + 60)." - S
- Auto-suspend: "we recommend setting it to a low value (for example, 5 or 10 minutes or less) because Snowflake utilizes per-second billing" - S
- Thrash warning: "each time it resumes, you are billed for the minimum credit usage (that is, 60 seconds)." - S
- Disable: "To disable auto-suspend, you must explicitly select Never in the web interface, or specify 0 or NULL in SQL." - S
- Cache: "This cache is dropped when the warehouse is suspended, which might result in slower initial performance for some queries after the warehouse is resumed." - S
- Trade-off: "consider the trade-off between saving credits by suspending a warehouse versus maintaining the cache of data from previous queries" - S
- Sizing experiments: queries "that you know will typically complete within 5 to 10 minutes (or less)." - S
- Scale up vs out: "Scale up by resizing a warehouse." / "Scale out by adding clusters to a multi-cluster warehouse (requires Snowflake Enterprise Edition or" higher) - S
- "warehouse resizing is not intended for handling concurrency issues" - S

---

## 6. Compute, cloud services, serverless, storage, data transfer

### Understanding compute cost
https://docs.snowflake.com/en/user-guide/cost-understanding-compute - read 7 December 2026

- Four kinds of compute: Virtual Warehouse compute, Serverless compute, Compute pools (Snowpark Container Services), Cloud Services compute - S
- Cloud services rule: "Usage for cloud services is charged only if the daily consumption of cloud services exceeds 10% of the daily usage of virtual warehouses." - S
- "The charge is calculated daily (in the UTC time zone)." - S
- "Serverless compute does not factor into the 10% adjustment for cloud services." - S
- "The daily adjustment never exceeds actual cloud services usage for that day. Thus, the total monthly adjustment may be significantly less than 10%." - S
- Worked table (S): Nov 1: compute 100, CS 20, adjustment -10, billed 110. Nov 2: 120, 10, -10, 120. Nov 3: 80, 5, -5, 80. Nov 4: 100, 13, -10, 103. Total 400, 48, -35, 413.
- Serverless: "Compute-Hours are calculated on a per second basis, rounded up to the nearest whole second. The number of credits consumed per compute hour varies depending on the serverless feature." - S
- "Charges for both Snowflake-managed compute resources and Cloud Services appear as a single line item for that serverless feature." - S
- Credit: "A Snowflake credit is a unit of measure, and it is consumed only when a customer is using resources" - S
- Consumption Table: "You will be charged 4.4 Credits per hour of Cloud Services use." - S (PDF, section 8)

### Understanding overall cost
https://docs.snowflake.com/en/user-guide/cost-understanding-overall - read 7 December 2026

- "The billed cost of using compute resources is calculated by multiplying the number of consumed credits by the price of a credit." - S
- "Storage is calculated monthly based on the average number of on-disk bytes stored each day in your Snowflake account." - S
- "Snowflake does not charge data ingress fees to bring data into your account, but does charge for data egress." - S
- Worked example (Standard Edition): compute 4,464 credits "@ $2/credit" = $8928; storage 65 TB "@ $23/TB" = $1495; total $10,423 - S. Note: the example's finance row says "5 Users" while the prose says "seven finance users" (doc inconsistency).

### Understanding storage cost
https://docs.snowflake.com/en/user-guide/cost-understanding-data-storage - read 7 December 2026

- "The monthly costs for storing data in Snowflake are based on a flat rate per terabyte (TB)." - S
- "Storage is billed monthly based on the average number of on-disk bytes (compressed) stored each day in your account during the month." - S
- Includes staged files, tables incl. Time Travel history, Fail-safe, and clones referencing deleted data - S
- "Time Travel and Fail-safe fees are calculated for each 24-hour period (that is, 1 day) from the time the data changed." - S

### Understanding data transfer cost
https://docs.snowflake.com/en/user-guide/cost-understanding-data-transfer - read 7 December 2026

- "Snowflake charges a per-byte fee for data egress when users transfer data from a Snowflake account into a different region on the same cloud platform or into a completely different cloud platform." - S
- "Data transfers within the same region are free." - S
- Features that incur transfer: unloading (COPY INTO location), replication, external network access, copy files, external functions - S
- AWS US East (Northern Virginia) egress per TB, Consumption Table 4(a): same region $0.00; SPCS/Postgres same region $3.07; same cloud different region $20.00; different cloud or internet $90.00 - S (PDF)

---

## 7. Resource monitors and budgets

### Working with resource monitors
https://docs.snowflake.com/en/user-guide/resource-monitors - read 7 December 2026

- "Resource monitors work for warehouses only. You can't use a resource monitor to track spending associated with serverless features and AI services." - S
- "To monitor credit consumption by these features, use a budget instead." - S
- "Only users with the ACCOUNTADMIN role can create a resource monitor" - S
- Credit quota: "the number of Snowflake credits allocated to the monitor for the specified frequency interval." - S
- Quota includes cloud services: "Credit quota accounts for credits consumed by both user-managed virtual warehouses and virtual warehouses used by cloud services." - S
- "Resource monitor limits do not take into account the daily 10% adjustment for cloud services." - S
- Default schedule: used credits "reset to 0 at the beginning of each calendar month" - S
- Frequency values: Daily, Weekly, Monthly, Yearly, Never - S
- "regardless of the time specified in the start date and time, resource monitors reset at 12:00 AM UTC." - S
- Monitor types: "An account can only have one account monitor." / "each warehouse can only be assigned to one resource monitor." - S
- Actions: Notify & Suspend, Notify & Suspend Immediately, Notify. Limits: "One Suspend action. One Suspend Immediate action. Up to five Notify actions." - S
- "actions support thresholds greater than 100." - S
- SQL syntax (CREATE RESOURCE MONITOR, https://docs.snowflake.com/en/sql-reference/sql/create-resource-monitor): "ON <threshold> PERCENT DO { SUSPEND | SUSPEND_IMMEDIATE | NOTIFY }" - S
- SUSPEND: "Suspend all assigned warehouses while allowing currently running queries to complete." - S
- SUSPEND_IMMEDIATE: "Suspend all assigned warehouses immediately and cancel any currently running queries or statements using the warehouses." - S
- Serverless excluded: account-level monitor "does not control credit usage by the Snowflake-provided compute resources for serverless features (for example, Snowpipe, automatic reclustering, and materialized views)." - S
- New wording: suspend actions now "disable" Adaptive Warehouses, while standard warehouses are suspended - S

### Monitor credit usage with budgets
https://docs.snowflake.com/en/user-guide/budgets - read 7 December 2026

- "A budget defines a monthly spending limit on the compute costs for a Snowflake account or a custom group of Snowflake objects." - S
- "The account budget monitors spending for all credit usage in the account." - S
- Custom budget: monitors "a specific group of supported objects" - S
- "The spending limit is expressed in Snowflake credits and is used for alerting and notification purposes only." - S
- Interval: "starts at 12:00 AM UTC on the first day of the month and ends at 11:59 PM UTC on the last day of the month." - S
- Refresh: "By default, the budget refresh interval is up to 6.5 hours. You can reduce the budget refresh interval to one hour" - S
- "A budget with a one-hour refresh interval is known as a low latency budget." - S
- "Setting the refresh interval to one hour increases the compute cost of the budget by a factor of 12." - S
- Supported services include (account and custom): AI_INFERENCE, AI_SERVICES, AUTO_CLUSTERING, COPY_FILES, DATA_QUALITY_MONITORING, MATERIALIZED_VIEW, PIPE, QUERY_ACCELERATION, REPLICATION, SEARCH_OPTIMIZATION, SERVERLESS_ALERTS, SERVERLESS_TASK, SNOWPARK_CONTAINER_SERVICES, SNOWPIPE_STREAMING, TELEMETRY_DATA_INGEST, WAREHOUSE_METERING - S
- Notifications: email, cloud queue (Amazon SNS, Azure Event Grid, Google Cloud PubSub) or webhook (Slack, Microsoft Teams, PagerDuty) - S
- Actions: budgets can "call user-defined stored procedures" at thresholds or cycle start, e.g. "suspending warehouses" - S
- Per-user quotas are "a separate object from budgets" managed on the same Budgets tab - S

---

## 8. Credit price and the Snowflake Service Consumption Table

PDF: "Snowflake Service Consumption Table" - https://www.snowflake.com/legal-files/CreditConsumptionTable.pdf - read 7 December 2026 (fetched via WebFetch, text extracted locally with pypdf, 26 pages)

- Version: "Snowflake Service Consumption Table Effective: December 3, 2026" - S
- Terminology: credits are now called "Platform Credits"; footnote 1: "Snowflake Credits" or "Credits" "shall be interpreted to refer to Platform Credits." Separate "AI Credits" exist - S
- Minimums: "when a Virtual Warehouse or a Postgres Compute Node is started or resumed, a minimum of one minute's worth of Platform Credits will be consumed" - S
- Interactive warehouse: "a minimum of sixty (60) minutes' worth of Platform Credits will be consumed" - S
- SPCS Compute Node: "a minimum of five minutes' worth of Platform Credits will be consumed" - S
- After the minimum: "charged on a per second basis, rounded up to the nearest whole second." - S
- Cloud services: "Your daily use of Cloud Services will not incur any charges if the daily Platform Credits charged for such use is less than or equal to 10% of the daily Platform Credits consumed for use of Virtual Warehouse Services" - S
- Serverless: "One "Compute-Hour" is defined as the computing resources comparable to running an XS Virtual Warehouse for one hour." - S
- Serverless rate: "billed at the rate of one Platform Credit per Compute-Hour, multiplied by the applicable feature multiplier in Table 5." - S

### Table 1(a) Standard warehouse (Gen1), Platform Credits per hour - S
XS 1, S 2, M 4, L 8, XL 16, 2XL 32, 3XL 64, 4XL 128, 5XL 256, 6XL 512 (5XL/6XL footnote: "may not be GA in all Regions")

### Table 1(b) Gen 2 warehouse, Platform Credits per hour - S
| Cloud | XS | S | M | L | XL | 2XL | 3XL | 4XL |
|---|---|---|---|---|---|---|---|---|
| AWS | 1.35 | 2.7 | 5.4 | 10.8 | 21.6 | 43.2 | 86.4 | 172.8 |
| Azure | 1.25 | 2.5 | 5 | 10 | 20 | 40 | 80 | 160 |
| GCP | 1.35 | 2.7 | 5.4 | 10.8 | 21.6 | 43.2 | 86.4 | 172.8 |

### Table 1(c) Snowpark-optimized, Platform Credits per hour - S
| Constraint | XS | S | M | L | XL | 2XL | 3XL | 4XL | 5XL | 6XL |
|---|---|---|---|---|---|---|---|---|---|---|
| MEMORY_1X | 1.00 | 2.00 | 4.00 | 8.00 | 16.00 | 32.00 | 64.00 | 128.00 | - | - |
| MEMORY_1X_x86 | 1.10 | 2.20 | 4.40 | 8.80 | 17.60 | 35.20 | 70.40 | 140.80 | - | - |
| MEMORY_16X | - | - | 6.00 | 12.00 | 24.00 | 48.00 | 96.00 | 192.00 | 384.00 | 768.00 |
| MEMORY_16X_x86 | - | - | 6.25 | 12.50 | 25.00 | 50.00 | 100.00 | 200.00 | - | - |
| MEMORY_64X (preview) | - | - | - | 15.00 | 30.00 | 60.00 | 120.00 | 240.00 | - | - |
| MEMORY_64X_x86 (preview) | - | - | - | 16.00 | 32.00 | 64.00 | 128.00 | 256.00 | - | - |

### Table 1(d) Interactive Warehouse, Platform Credits per hour - S
XS 0.6, S 1.2, M 2.4, L 4.8, XL 9.6, 2XL 19.2, 3XL 38.4, 4XL 76.8

### Table 2(a) On Demand Platform Credit Pricing, AWS US East (Northern Virginia) - S
Standard $2.00, Enterprise $3.00, Business Critical $4.00, VPS $6.00 (VPS footnote: "only available if specified on an Order Form. A separate annual fee per deployment is required")
Same in AWS US West (Oregon), AWS US East 2 (Ohio), Azure East US 2, GCP US Central 1. Other examples: AWS EU Frankfurt $2.60/$3.90/$5.20/$7.80; AWS AP Singapore $2.50/$3.70/$5.00/$7.50; AWS AP Tokyo $2.85/$4.30/$5.70/$8.55.

### Table 3(a) Standard Storage Pricing, AWS US East (Northern Virginia) - S
On Demand $23.00 per TB/month. Capacity Tier 1 $23.00 down to Tier 7 $13.80.

### Table 2(b) AI Credit Pricing - S
On Demand: Global $2.00, Regional $2.20 per AI Credit.

### Table 5 Serverless Feature Table (Snowflake-managed compute multiplier / Cloud Services multiplier / unit charge) - S
- Snowpipe: - / - / "0.0037 Platform Credits per GB" (text files charged on uncompressed size)
- Snowpipe Streaming: - / - / "0.0037 Platform Credits per uncompressed GB" (high performance architecture)
- Snowpipe Streaming Classic: 1 / - / "0.01 Platform Credits per client instance per hour"
- Serverless Tasks: 0.9 / 1
- Serverless Tasks Flex: 0.5 / 1
- Search Optimization Service: 2 / 1
- Materialized Views maintenance: 2 / 1
- Clustering Classic (automatic clustering): 2 / 1
- Query Acceleration: 1 / -
- Replication Classic: 2 / 0.35
- Serverless Alerts: 0.9 / 1
- Data Quality Monitoring: 2 / 1
- Table Optimization: 0.75 / 1
- Trust Center: 1 / 1
- Dynamic tables: NOT listed in Table 5 (dynamic tables refresh on a user warehouse; no serverless row found)

### Cortex AI functions - S
Listed in "Table 6(a): Snowflake AI Features Table, Cortex AI Functions", billed in AI Credits per one million tokens (input / output / cached input). Further AI tables 6(b) to 6(i) cover Cortex Inference, Cortex Agents and Snowflake CoWork, fine-tuning, provisioned throughput, training.

### Pricing page
https://www.snowflake.com/en/pricing-options/ - read attempt 7 December 2026: HTTP 403 for both curl and WebFetch. Could not read. All prices above come from the Consumption Table PDF instead.

---

## 9. Trial accounts

Page: "Trial accounts" - https://docs.snowflake.com/en/user-guide/admin-trial-account - read 7 December 2026

- "To sign up for a trial account, all you need is a valid email address; no payment information or other qualifying information is required." - S
- "When you sign up for a trial account, you select your cloud platform, region, and Snowflake Edition." - S
- "The trial continues for 30 days (from the sign-up date) or until you've depleted your free usage balance, whichever occurs first." - S
- "At the end of the trial, the account is suspended. You can still log into a suspended account, but you cannot use any features" - S
- "If you don't upgrade before the trial period ends, the account is suspended and any unused free usage balance expires." - S
- AI: "AI features are disabled by default on self-service trial accounts until you add a credit card to the account." - S
- "Adding a credit card doesn't upgrade the trial to a paid account or end the trial period." - S
- Not available on trials: External network access, Hybrid tables, Outbound private connectivity, Snowflake Openflow, Duo MFA - S
- Storage on trial: "subtracted from your free usage balance based on the standard On-Demand cost of a TB in your cloud platform and region." - S
- Tip: "Choosing a short auto-suspend time period (e.g. 5 minutes or less) can reduce credit consumption." - S
- Upgrade: "Any remaining free trial credits still apply." Threshold billing may charge "one or more times before the end of each calendar month" - S
- Cancel: "trial accounts cannot be canceled through the web interface. To cancel an account, you must contact Snowflake Support." - S
- The docs page does NOT state a dollar amount.

Signup site: https://signup.snowflake.com/ - read 7 December 2026 (strings read from the page's own JS bundle /static/js/signup.696-235ad8f.js; which string shows depends on campaign)
- "Start your 30-day free Snowflake trial which includes $400 worth of free usage" - S
- "Try Snowflake's AI Data Cloud free for 30 days with $400 in usage." - S
- Edition picker: "Choose your Snowflake edition" with options "Enterprise (Most popular)", "Business Critical", and an edition-standard option - S
- Campaign variants exist: "120-day free trial" (hackathon/promotional) and a "$400 in credits" CoCo variant "Includes $40 USD for inference credits and $360 for compute or storage for the first 30 days of trial." - S. Teach the default: 30 days, $400.
- Search snippets also say cloud/region/edition cannot be changed after signup - R (WebSearch summary of signup pages, not read verbatim)

---

## 10. Snowflake editions

Page: "Snowflake editions" - https://docs.snowflake.com/en/user-guide/intro-editions - read 7 December 2026
Columns read from the page's feature tables in order Standard / Enterprise / Business Critical / VPS. Tier S for all rows.

| Feature (verbatim row text, shortened) | Std | Ent | BC | VPS |
|---|---|---|---|---|
| "Standard Time Travel (up to 1 day)" | Y | Y | Y | Y |
| "Extended Time Travel (up to 90 days)." | - | Y | Y | Y |
| "Fail-safe" (7 days beyond Time Travel) | Y | Y | Y | Y |
| "Multi-cluster virtual warehouses" | - | Y | Y | Y |
| "Materialized views, with automatic maintenance of results." | - | Y | Y | Y |
| "Search optimization for point lookup queries" | - | Y | Y | Y |
| "Query acceleration" | - | Y | Y | Y |
| "Column-level Security to apply masking policies" | - | Y | Y | Y |
| "Row-level Security to apply row access policies" | - | Y | Y | Y |
| "Object tags" ("Some tagging features require Enterprise Edition or higher.") | Y | Y | Y | Y |
| "Periodic rekeying of encrypted data" | - | Y | Y | Y |
| "Data Quality and data metric functions" | - | Y | Y | Y |
| "Dynamic tables" | Y | Y | Y | Y |
| "Snowpark" (libraries and runtimes) | Y | Y | Y | Y |
| "Customer-managed encryption keys through Tri-Secret Secure." | - | - | Y | Y |
| "private connectivity to the Snowflake service using AWS PrivateLink, Azure Private Link, or Google Cloud Private Service Connect" | - | - | Y | Y |
| "Support for PHI data (in accordance with HIPAA and HITRUST CSF regulations)." | - | - | Y | Y |
| "Failover and failback between Snowflake accounts" | - | - | Y | Y |

- "Business Critical Edition, formerly known as Enterprise for Sensitive Data (ESD)" - S
- VPS: "in a completely separate Snowflake environment, isolated from all other Snowflake accounts" - S
- Snowpark-optimized warehouses: no edition row on the editions page; Snowpark is listed for all editions. Not stated as edition-gated - S (absence)

---

## 11. SnowPro Core certification

Page: "SnowPro Core Certification" (COF-C03) - https://learn.snowflake.com/en/certifications/snowpro-core-c03/ - read 7 December 2026 (Exam Details tab read from the page's data file https://learn.snowflake.com/en/page-data/certifications/snowpro-core-c03/page-data.json)

- "Exam Version: COF-C03" - S
- "Total Number of Questions: 100" - S
- "Question Types: Multiple Select, Multiple Choice" - S
- "Time Limit: 115 minutes" - S
- "Languages: English, Japanese, Korean, French, Spanish" - S
- "Registration fee: $175 USD" / "India Registration fee: $140 USD" - S
- "Passing Score: 750 + Scaled Scoring from 0 - 1000" - S
- "Prerequisites: No prerequisites" ; candidate profile "6 or more months of experience using Snowflake" - S
- Delivery: Online Proctoring, Onsite Testing Centers - S
- Domain weightings (COF-C03) - S:
  - 1.0 Snowflake AI Data Cloud Features & Architecture - 31%
  - 2.0 Account Management and Data Governance - 20%
  - 3.0 Data Loading, Unloading, and Connectivity - 18%
  - 4.0 Performance Optimization, Querying, and Transformation - 21%
  - 5.0 Data Collaboration - 10%
- Study guide link: https://learn.snowflake.com/en/certifications/snowpro-core-c03/?pdf_name=SnowProCoreStudyGuideC03 - S (link read; PDF itself not opened)
- COF-C02: the old /certifications/snowpro-core page-data returns 404; the certifications hub lists only C03 for Core - S (absence). Retirement date "May 14, 2026" and C03 launch "February 16" (2026) - R (WebSearch summary of third-party prep sites; not found on a Snowflake page)
- Recommended prep named on page: "Snowflake Fundamentals" (ILT), "SnowPro Core Certification On-Demand Preparation Course", "SnowPro Practice Exam: Core" - S

### Hands-On Essentials badges
Page: "Hands-On Essentials Track" - https://learn.snowflake.com/en/pages/hands-on-essentials-track/ - read 7 December 2026 (page-data file)
- "The courses in this track are free, and many of the badges are also free!" - S
- Badge 1: Data Warehousing Workshop; Badge 2: Collab, Marketplace & Cost Estimation Workshop; Badge 3: Data Application Builders Workshop; Badge 4: Data Lake Workshop; Badge 5: Data Engineering Workshop; Badge 6: Data Science Workshop - S
- "Snowflake University (aka Uni) offers a badge program called Hands-On Essentials" - S (cert page)

---

## Renames and fast-moving

- Gen2 default flipped: Gen2 page and CREATE WAREHOUSE now say default GENERATION = '2'; the Overview page still says Gen2 is "currently are not the default". Seen 7 December 2026. Gen2 also named "Next-generation standard warehouses" in docs navigation.
- Multi-cluster scaling policy text rewritten: old "20 seconds / 2-3 checks / 5-6 checks" rules gone; new text keys on MAX_CLUSTER_COUNT 10 and "sustained period of low load". Legacy policy "has been removed". Seen 7 December 2026.
- "Credits" renamed "Platform Credits" in the Consumption Table, alongside new "AI Credits" (Table 2(b)). Consumption Table effective December 3, 2026.
- "Automatic Clustering" appears as "Clustering Classic" and "Replication" as "Replication Classic" in Table 5; new "Optima Clustering" and "Replication - Optimized Refresh" rows. 7 December 2026.
- New warehouse types: ADAPTIVE (WAREHOUSE_TYPE value, "Adaptive Warehouse", preview) and Interactive warehouses (60-minute minimum billing). Resource monitors now "disable" Adaptive Warehouses. 7 December 2026.
- Snowpark-optimized gained MEMORY_64X / MEMORY_64X_x86 (1 TB, preview, AWS only).
- Business Critical "formerly known as Enterprise for Sensitive Data (ESD)" (long-standing rename).
- SnowPro Core: COF-C03 is live; C02 page removed (404). SnowPro Advanced: Architect "ARA-C02 will be available beginning December 15, 2026" (certifications hub banner).
- Trial: AI features off by default until a credit card is added; campaign variants (120-day, CoCo $40 + $360) exist on the signup site.
- Budgets: low latency budget (1-hour refresh, 12x cost) and per-user quotas are newer additions.

## Could not read

- https://www.snowflake.com/en/pricing-options/ - HTTP 403 (curl and WebFetch). Prices taken from the Consumption Table PDF instead.
- https://www.snowflake.com/en/snowflake-trial/ and the getting-started guide on snowflake.com - HTTP 403.
- Snowsight default auto-suspend value (vs SQL default 600 seconds): not stated on any page read.
- COF-C02 retirement date and COF-C03 release date on a Snowflake-owned page: not found; only third-party reports (R).
- SnowPro Core C03 study guide PDF contents (only its link was read).
- Old multi-cluster wording (20 seconds, 1-minute checks, 2-3 and 5-6 checks): not present on the current page, so not quotable.
