# Sources: pipelines, performance, Snowpark, Cortex AI

Researched 7 December 2026. Tier S = read at the primary source on that date. Tier R = reported (seen in a search result or secondary page, not read at source), with where it was seen.

Note on method: quotes were extracted from the live page by a fetch tool; each is short and should be spot-checked against the page before it goes on a public course page.

---

## 1. Loading

### Stages

- "A user stage is allocated to each user for storing files." - Overview of data loading - https://docs.snowflake.com/en/user-guide/data-load-overview - read 7 December 2026 - S
- "A table stage is available for each table created in Snowflake." - Overview of data loading - https://docs.snowflake.com/en/user-guide/data-load-overview - read 7 December 2026 - S
- "A named internal stage is a database object created in a schema." - Overview of data loading - https://docs.snowflake.com/en/user-guide/data-load-overview - read 7 December 2026 - S
- "A named external stage is a database object created in a schema." (supported services listed: "Amazon S3", "Google Cloud Storage", "Microsoft Azure") - Overview of data loading - https://docs.snowflake.com/en/user-guide/data-load-overview - read 7 December 2026 - S
- "User stages are referenced using @~; e.g. use LIST @~ to list the files in a user stage." - Choosing an internal stage for local files - https://docs.snowflake.com/en/user-guide/data-load-local-file-system-create-stage - read 7 December 2026 - S
- "A table stage has the same name as the table." - Choosing an internal stage for local files - https://docs.snowflake.com/en/user-guide/data-load-local-file-system-create-stage - read 7 December 2026 - S
- "Named stages are database objects that provide the greatest degree of flexibility for data loading" - Choosing an internal stage for local files - https://docs.snowflake.com/en/user-guide/data-load-local-file-system-create-stage - read 7 December 2026 - S
- "@~[/<path>]" "Files are in the stage for the current user." and "@[<namespace>.]%<table_name>[/<path>]" "Files are in the stage for the specified table." - COPY INTO <table> - https://docs.snowflake.com/en/sql-reference/sql/copy-into-table - read 7 December 2026 - S

### PUT

- "You must specify an internal stage in the PUT command when uploading files to Snowflake." - Choosing an internal stage for local files - https://docs.snowflake.com/en/user-guide/data-load-local-file-system-create-stage - read 7 December 2026 - S

### File formats

- "TYPE = CSV | JSON | AVRO | ORC | PARQUET | XML" - COPY INTO <table> (syntax) - https://docs.snowflake.com/en/sql-reference/sql/copy-into-table - read 7 December 2026 - S

### COPY INTO options

- ON_ERROR: "For bulk loading, the default value is ABORT_STATEMENT." (Snowpipe default is SKIP_FILE; CONTINUE and SKIP_FILE are the other values) - COPY INTO <table> - https://docs.snowflake.com/en/sql-reference/sql/copy-into-table - read 7 December 2026 - S
- VALIDATION_MODE RETURN_n_ROWS: "Validates the specified number of rows, if no errors are encountered." - COPY INTO <table> - https://docs.snowflake.com/en/sql-reference/sql/copy-into-table - read 7 December 2026 - S
- VALIDATION_MODE RETURN_ERRORS: "Returns all errors (parsing, conversion, etc.) across all files specified in the COPY statement." - COPY INTO <table> - https://docs.snowflake.com/en/sql-reference/sql/copy-into-table - read 7 December 2026 - S

### Load metadata (64 days)

- Load status is unknown when "The initial set of data was loaded into the table more than 64 days earlier." (LOAD_UNCERTAIN_FILES and FORCE override) - COPY INTO <table> - https://docs.snowflake.com/en/sql-reference/sql/copy-into-table - read 7 December 2026 - S

### File sizing

- "we recommend aiming to produce data files roughly 100-250 MB (or larger) in size compressed." - Preparing your data files - https://docs.snowflake.com/en/user-guide/data-load-considerations-prepare - read 7 December 2026 - S
- "Loading very large files (for example, 100 GB or larger) is not recommended." - Preparing your data files - https://docs.snowflake.com/en/user-guide/data-load-considerations-prepare - read 7 December 2026 - S
- "Aggregate smaller files to minimize the processing overhead for each file." - Preparing your data files - https://docs.snowflake.com/en/user-guide/data-load-considerations-prepare - read 7 December 2026 - S

### Snowpipe

- "Snowpipe continuously loads data from files into standard tables." - Snowpipe introduction - https://docs.snowflake.com/en/user-guide/data-load-snowpipe-intro - read 7 December 2026 - S
- "serverless compute that Snowflake manages." - Snowpipe introduction - https://docs.snowflake.com/en/user-guide/data-load-snowpipe-intro - read 7 December 2026 - S
- "By default, Snowpipe doesn't load any file that contains an error." - Snowpipe introduction - https://docs.snowflake.com/en/user-guide/data-load-snowpipe-intro - read 7 December 2026 - S
- "Each pipe keeps load metadata, which is a record of the files that it processed in the last 14 days." - Snowpipe introduction - https://docs.snowflake.com/en/user-guide/data-load-snowpipe-intro - read 7 December 2026 - S
- "typically accesses cloud storage through a storage integration." - Snowpipe introduction - https://docs.snowflake.com/en/user-guide/data-load-snowpipe-intro - read 7 December 2026 - S

### Snowpipe billing (per-GB model)

- "Snowpipe charges a fixed number of credits for each GB of data that your pipes load." - Snowpipe costs - https://docs.snowflake.com/en/user-guide/data-load-snowpipe-billing - read 7 December 2026 - S
- "There's no per-file charge" (older model charged "a fee for every 1,000 files") - Snowpipe costs - https://docs.snowflake.com/en/user-guide/data-load-snowpipe-billing - read 7 December 2026 - S
- Billed size: text files (CSV, JSON, XML) "Uncompressed size"; binary (Avro, ORC, Parquet) "Size in storage (observed size), regardless of compression" - Snowpipe costs - https://docs.snowflake.com/en/user-guide/data-load-snowpipe-billing - read 7 December 2026 - S
- Change dates: Business Critical and VPS accounts "August 1, 2025"; Standard and Enterprise accounts "December 8, 2025" - Snowpipe costs - https://docs.snowflake.com/en/user-guide/data-load-snowpipe-billing - read 7 December 2026 - S
- Rate 0.0037 credits per GB - R (the billing page points to the Service Consumption Table; the figure was reported via a December 8, 2025 release note referenced by that page, not read in the consumption table itself)

### Storage integrations

- "stores a generated identity and access management (IAM) entity for your external cloud storage" - CREATE STORAGE INTEGRATION - https://docs.snowflake.com/en/sql-reference/sql/create-storage-integration - read 7 December 2026 - S
- "This option allows users to avoid supplying credentials when creating stages or when loading or unloading data." - CREATE STORAGE INTEGRATION - https://docs.snowflake.com/en/sql-reference/sql/create-storage-integration - read 7 December 2026 - S

---

## 2. Semi-structured data

- "A VARIANT value can have a maximum size of up to 128 MB of uncompressed data." - Semi-structured data types - https://docs.snowflake.com/en/sql-reference/data-types-semistructured - read 7 December 2026 - S
- "in practice, the maximum size is usually smaller because of internal overhead." - Semi-structured data types - https://docs.snowflake.com/en/sql-reference/data-types-semistructured - read 7 December 2026 - S
- (The page carries no note about the change from the older 16 MB limit and no bundle date - see Could not read.)
- "Insert a colon : between the VARIANT column name and any first-level element" - Querying semi-structured data - https://docs.snowflake.com/en/user-guide/querying-semistructured - read 7 December 2026 - S
- "Use dot notation to traverse a path in a JSON object" - Querying semi-structured data - https://docs.snowflake.com/en/user-guide/querying-semistructured - read 7 December 2026 - S
- "the column name is case-insensitive but element names are case-sensitive." - Querying semi-structured data - https://docs.snowflake.com/en/user-guide/querying-semistructured - read 7 December 2026 - S
- "You can eliminate the double quotes by explicitly casting the values." (:: cast) - Querying semi-structured data - https://docs.snowflake.com/en/user-guide/querying-semistructured - read 7 December 2026 - S
- "Parse text as a JSON document using the PARSE_JSON function." - Querying semi-structured data - https://docs.snowflake.com/en/user-guide/querying-semistructured - read 7 December 2026 - S
- "Flattens (explodes) compound values into multiple rows." - FLATTEN - https://docs.snowflake.com/en/sql-reference/functions/flatten - read 7 December 2026 - S
- FLATTEN output columns - FLATTEN - https://docs.snowflake.com/en/sql-reference/functions/flatten - read 7 December 2026 - S
  - SEQ: "A unique sequence number associated with the input record"
  - KEY: "For maps or objects, this column contains the key to the exploded value."
  - PATH: "The path to the element within a data structure that needs to be flattened."
  - INDEX: "The index of the element, if it is an array; otherwise NULL."
  - VALUE: "The value of the element of the flattened array/object."
  - THIS: "The element being flattened (useful in recursive flattening)."
- LATERAL: "TABLE(FLATTEN(...)) and LATERAL FLATTEN(...) produce the same result." (for single-level arrays) - FLATTEN - https://docs.snowflake.com/en/sql-reference/functions/flatten - read 7 December 2026 - S

---

## 3. Streams, tasks, dynamic tables

### Streams

- "A stream object records data manipulation language (DML) changes made to tables." - Introduction to streams - https://docs.snowflake.com/en/user-guide/streams-intro - read 7 December 2026 - S
- Offset: a stream stores a position in the source history the page calls an "offset" - Introduction to streams - https://docs.snowflake.com/en/user-guide/streams-intro - read 7 December 2026 - S
- METADATA$ACTION: "Indicates the DML operation (INSERT, DELETE) recorded." - Introduction to streams - https://docs.snowflake.com/en/user-guide/streams-intro - read 7 December 2026 - S
- METADATA$ISUPDATE: "Updates to rows in the source object are represented as a pair of DELETE and INSERT records." - Introduction to streams - https://docs.snowflake.com/en/user-guide/streams-intro - read 7 December 2026 - S
- METADATA$ROW_ID: "Specifies a unique, immutable row ID for tracking changes over time." - Introduction to streams - https://docs.snowflake.com/en/user-guide/streams-intro - read 7 December 2026 - S
- "An append-only stream exclusively tracks row inserts." - Introduction to streams - https://docs.snowflake.com/en/user-guide/streams-intro - read 7 December 2026 - S
- "A stream becomes stale when its offset falls outside of the data retention period for its source table." - Introduction to streams - https://docs.snowflake.com/en/user-guide/streams-intro - read 7 December 2026 - S
- "Enabling change tracking adds several hidden columns to the table and begins storing change tracking metadata." - Introduction to streams - https://docs.snowflake.com/en/user-guide/streams-intro - read 7 December 2026 - S

### Tasks

- Serverless: "Snowflake predicts resources that are needed and assigns them automatically." - Introduction to tasks - https://docs.snowflake.com/en/user-guide/tasks-intro - read 7 December 2026 - S
- User-managed: "With this model, you have full control of the compute resources used for each workload." - Introduction to tasks - https://docs.snowflake.com/en/user-guide/tasks-intro - read 7 December 2026 - S
- Interval example "SCHEDULE='10 SECONDS'"; CRON: "To define a schedule based on a specific time or day, use the SCHEDULE" parameter (with USING CRON) - Introduction to tasks - https://docs.snowflake.com/en/user-guide/tasks-intro - read 7 December 2026 - S
- "When a task is created, it starts as suspended." - Introduction to tasks - https://docs.snowflake.com/en/user-guide/tasks-intro - read 7 December 2026 - S
- "To allow a task to follow a schedule or detect events continuously, use ALTER TASK ... RESUME." - Introduction to tasks - https://docs.snowflake.com/en/user-guide/tasks-intro - read 7 December 2026 - S
- Stream trigger example: "WHEN SYSTEM$STREAM_HAS_DATA('orders_stream')" - Introduction to tasks - https://docs.snowflake.com/en/user-guide/tasks-intro - read 7 December 2026 - S
- "The root task defines when the task graph runs." - Task graphs - https://docs.snowflake.com/en/user-guide/tasks-graphs - read 7 December 2026 - S
- Children use "CREATE TASK .. AFTER to select the parent tasks." - Task graphs - https://docs.snowflake.com/en/user-guide/tasks-graphs - read 7 December 2026 - S
- "also known as a directed acyclic graph (DAG)." - Task graphs - https://docs.snowflake.com/en/user-guide/tasks-graphs - read 7 December 2026 - S
- "A task graph is limited to a maximum of 1000 tasks." - Task graphs - https://docs.snowflake.com/en/user-guide/tasks-graphs - read 7 December 2026 - S

### Dynamic tables

- "A dynamic table materializes the results of a SELECT query and keeps them up to date." - Dynamic tables - https://docs.snowflake.com/en/user-guide/dynamic-tables-about - read 7 December 2026 - S
- "Target lag tells Snowflake how fresh the data must be." - Dynamic tables - https://docs.snowflake.com/en/user-guide/dynamic-tables-about - read 7 December 2026 - S
- TARGET_LAG = DOWNSTREAM: tables "refresh only when their downstream dependents need fresh data." - Dynamic tables - https://docs.snowflake.com/en/user-guide/dynamic-tables-about - read 7 December 2026 - S
- "The virtual warehouse runs each refresh query." - Dynamic tables - https://docs.snowflake.com/en/user-guide/dynamic-tables-about - read 7 December 2026 - S
- Refresh modes - Dynamic tables - https://docs.snowflake.com/en/user-guide/dynamic-tables-about - read 7 December 2026 - S
  - "INCREMENTAL processes only the rows that changed since the last refresh."
  - "FULL refreshes the entire result set."
  - "AUTO lets Snowflake choose at creation time."
- "Virtual warehouse compute is the primary cost for most dynamic table workloads." - Dynamic table costs - https://docs.snowflake.com/en/user-guide/dynamic-tables-cost - read 7 December 2026 - S
- Cloud services: "Metadata checks that detect upstream changes and decide whether a warehouse refresh is needed." (billed only above the daily threshold) - Dynamic table costs - https://docs.snowflake.com/en/user-guide/dynamic-tables-cost - read 7 December 2026 - S
- Storage: "Materialized results, Time Travel data, and fail-safe copies." - Dynamic table costs - https://docs.snowflake.com/en/user-guide/dynamic-tables-cost - read 7 December 2026 - S

---

## 4. Performance

- "The query execution plan is composed of operator nodes, which represent rowset operators." - Monitor query activity with Query Profile - https://docs.snowflake.com/en/user-guide/ui-query-profile - read 7 December 2026 - S
- Most Expensive Nodes: "The pane lists all nodes that lasted for 1% or longer of the total execution time of the query" - Query Profile - https://docs.snowflake.com/en/user-guide/ui-query-profile - read 7 December 2026 - S
- Spilling: "Bytes spilled to local storage" = "volume of data spilled to local disk."; category covers "operations where intermediate results do not fit in memory." - Query Profile - https://docs.snowflake.com/en/user-guide/ui-query-profile - read 7 December 2026 - S
- "Partitions total" = "total number of partitions in a given table."; "If the former is a small fraction of the latter, pruning is efficient." - Query Profile - https://docs.snowflake.com/en/user-guide/ui-query-profile - read 7 December 2026 - S
- "For persisted query results of all sizes, the cache expires after 24 hours." - Using persisted query results - https://docs.snowflake.com/en/user-guide/querying-persisted-results - read 7 December 2026 - S
- Retention can extend "up to a maximum of 31 days from the date and time that the query was first executed." - Using persisted query results - https://docs.snowflake.com/en/user-guide/querying-persisted-results - read 7 December 2026 - S
- "The new query matches the previously executed query exactly." and "The table data contributing to the query result has not changed." - Using persisted query results - https://docs.snowflake.com/en/user-guide/querying-persisted-results - read 7 December 2026 - S
- "Meeting all these conditions does not guarantee that Snowflake reuses the query results." - Using persisted query results - https://docs.snowflake.com/en/user-guide/querying-persisted-results - read 7 December 2026 - S
- "the cache is dropped when the warehouse is suspended" - Optimizing the warehouse cache - https://docs.snowflake.com/en/user-guide/performance-query-warehouse-cache - read 7 December 2026 - S (page does not use the words "local SSD")
- "Each micro-partition contains between 50 MB and 500 MB of uncompressed data." - Micro-partitions and data clustering - https://docs.snowflake.com/en/user-guide/tables-clustering-micropartitions - read 7 December 2026 - S
- Metadata "enables precise pruning of columns in micro-partitions" - Micro-partitions and data clustering - https://docs.snowflake.com/en/user-guide/tables-clustering-micropartitions - read 7 December 2026 - S
- "The smaller the average depth, the better clustered the table is with regards to the specified columns." - Micro-partitions and data clustering - https://docs.snowflake.com/en/user-guide/tables-clustering-micropartitions - read 7 December 2026 - S
- "Snowflake uses serverless compute resources to cluster a table for the first time." - Automatic Clustering - https://docs.snowflake.com/en/user-guide/tables-auto-reclustering - read 7 December 2026 - S
- "Automatic Clustering consumes Snowflake credits, but does not require you to provide a virtual warehouse." - Automatic Clustering - https://docs.snowflake.com/en/user-guide/tables-auto-reclustering - read 7 December 2026 - S
- "A point lookup query returns only one or a small number of distinct rows." - Search optimization service - https://docs.snowflake.com/en/user-guide/search-optimization-service - read 7 December 2026 - S
- "This feature requires Enterprise Edition (or higher)." - Search optimization service - https://docs.snowflake.com/en/user-guide/search-optimization-service - read 7 December 2026 - S
- "However, there is a cost for the storage and compute resources of maintenance." - Search optimization service - https://docs.snowflake.com/en/user-guide/search-optimization-service - read 7 December 2026 - S (page does not use the word "serverless")

---

## 5. Snowpark Python, Notebooks

- "A DataFrame represents a relational dataset that is evaluated lazily: it only executes when a specific action is triggered." - Working with DataFrames in Snowpark Python - https://docs.snowflake.com/en/developer-guide/snowpark/python/working-with-dataframes - read 7 December 2026 - S
- "An action causes the DataFrame to be evaluated and sends the corresponding SQL statement to the server for execution." - Working with DataFrames in Snowpark Python - https://docs.snowflake.com/en/developer-guide/snowpark/python/working-with-dataframes - read 7 December 2026 - S
- "process data in Snowflake without moving data to the system where your application code runs." - Snowpark Developer Guide for Python - https://docs.snowflake.com/en/developer-guide/snowpark/python/index - read 7 December 2026 - S
- UDTF: "processes data and returns data in a set of rows with one or more columns." - Snowpark Developer Guide for Python - https://docs.snowflake.com/en/developer-guide/snowpark/python/index - read 7 December 2026 - S
- "Write a stored procedure that you can call to process data, or automate with a task to build a data pipeline." - Snowpark Developer Guide for Python - https://docs.snowflake.com/en/developer-guide/snowpark/python/index - read 7 December 2026 - S
- Local testing framework intro: "This topic explains how to test your code locally when working with the Snowpark Python library." - Local testing framework - https://docs.snowflake.com/en/developer-guide/snowpark/python/testing-locally - read 7 December 2026 - S
- "is an emulator that allows you to create and operate on Snowpark Python DataFrames locally" - Local testing framework - https://docs.snowflake.com/en/developer-guide/snowpark/python/testing-locally - read 7 December 2026 - S
- Code: `session = Session.builder.config('local_testing', True).create()` - Local testing framework - https://docs.snowflake.com/en/developer-guide/snowpark/python/testing-locally - read 7 December 2026 - S
- Install extra `pip install "snowflake-snowpark-python[localtest]"`; Session.sql not supported locally - R (search-result summary of the same page; not re-read)
- snowflake-snowpark-python latest 1.59.0, released December 1, 2026; "Requires: Python <3.15, >=3.10"; classifiers 3.10, 3.11, 3.12, 3.13 - snowflake-snowpark-python - https://pypi.org/project/snowflake-snowpark-python/ - read 7 December 2026 - S
- "The default configuration for a Snowpark-optimized warehouse provides 16x memory per node compared to a standard warehouse." - Snowpark-optimized warehouses - https://docs.snowflake.com/en/user-guide/warehouses-snowpark-optimized - read 7 December 2026 - S
- "Snowpark-optimized warehouses are recommended for running Snowpark workloads such as code that has large memory requirements." (ML training via stored procedure is the page's example) - Snowpark-optimized warehouses - https://docs.snowflake.com/en/user-guide/warehouses-snowpark-optimized - read 7 December 2026 - S
- "Snowflake Notebooks is a unified development interface in Snowsight" - Snowflake Notebooks - https://docs.snowflake.com/en/user-guide/ui-snowsight/notebooks - read 7 December 2026 - S
- "The Warehouse Runtime offers the fastest way to start, with a familiar and generally available warehouse environment." - Snowflake Notebooks - https://docs.snowflake.com/en/user-guide/ui-snowsight/notebooks - read 7 December 2026 - S
- "The Container Runtime provides a more flexible environment that can support many different types of workloads" - Snowflake Notebooks - https://docs.snowflake.com/en/user-guide/ui-snowsight/notebooks - read 7 December 2026 - S
- "The original Snowflake Notebooks have been renamed to Legacy Notebooks." - Snowflake Notebooks - https://docs.snowflake.com/en/user-guide/ui-snowsight/notebooks - read 7 December 2026 - S
- "Notebooks in Workspaces is the next generation of Snowflake Notebooks," and "Snowflake will migrate all users to Notebooks in Workspaces over the next few quarters." - Snowflake Notebooks - https://docs.snowflake.com/en/user-guide/ui-snowsight/notebooks - read 7 December 2026 - S

---

## 6. Cortex AI

### AI Functions (current names)

Page title: "Snowflake Cortex AI Functions (including LLM functions)" - https://docs.snowflake.com/en/user-guide/snowflake-cortex/aisql - read 7 December 2026 - S

- AI_COMPLETE: "Generates a completion for a given text string or image using a selected LLM."
- AI_CLASSIFY: "Classifies text or images into user-defined categories."
- AI_FILTER: "Returns True or False for a given text or image input."
- AI_AGG: "Aggregates a text column and returns insights across multiple rows based on a user-defined prompt."
- AI_SUMMARIZE_AGG: "Aggregates a text column and returns a summary across multiple rows."
- AI_SENTIMENT: "Extracts sentiment from text."
- AI_EXTRACT: "Extracts information from an input string or file, for example, text, images, and documents."
- AI_TRANSLATE: "Translates text between supported languages."
- Also listed: AI_EMBED, AI_MULTI_EMBED, AI_SUMMARIZE, AI_SIMILARITY, AI_TRANSCRIBE, AI_PARSE_DOCUMENT, AI_REDACT; helpers TO_FILE, AI_COUNT_TOKENS, PROMPT.
- Access: "your role needs the USE AI FUNCTIONS account-level privilege and one of the CORTEX_USER or AI_FUNCTIONS_USER database roles." - same page - S

### Legacy SNOWFLAKE.CORTEX functions

- "For new use cases, start with AI_COMPLETE, which is the canonical surface going forward." - COMPLETE (SNOWFLAKE.CORTEX) - https://docs.snowflake.com/en/sql-reference/functions/complete-snowflake-cortex - read 7 December 2026 - S
- "This legacy function will be deprecated by the end of 2026." - COMPLETE (SNOWFLAKE.CORTEX) - https://docs.snowflake.com/en/sql-reference/functions/complete-snowflake-cortex - read 7 December 2026 - S
- "Migrating keeps your workloads supported" - Migrate legacy SNOWFLAKE.CORTEX functions to AI Functions - https://docs.snowflake.com/en/user-guide/snowflake-cortex/aisql-migrate-legacy-functions - read 7 December 2026 - S
- Mapping (same page, S): COMPLETE and TRY_COMPLETE -> AI_COMPLETE; SUMMARIZE -> AI_SUMMARIZE; TRANSLATE -> AI_TRANSLATE; SENTIMENT and ENTITY_SENTIMENT -> AI_SENTIMENT (output becomes a categories array, not a numeric score); CLASSIFY_TEXT -> AI_CLASSIFY; EXTRACT_ANSWER -> AI_EXTRACT; PARSE_DOCUMENT -> AI_PARSE_DOCUMENT; COUNT_TOKENS -> AI_COUNT_TOKENS; EMBED_TEXT_768/1024 -> AI_EMBED.
- 2026_08 bundle: accounts that "had no usage of any listed legacy function from July 9 through October 6, 2026" are classed inactive; for them legacy calls fail when the bundle is enabled; bundle "Disabled by default." - Legacy SNOWFLAKE.CORTEX functions removed in favor of AI Functions in inactive accounts - https://docs.snowflake.com/en/release-notes/bcr-bundles/2026_08/bcr-2432 - read 7 December 2026 - S

### Billing and roles

- "Snowflake Cortex AI functions incur compute cost based on the number of tokens processed." - Cost considerations for AI Functions - https://docs.snowflake.com/en/user-guide/snowflake-cortex/aisql-cost - read 7 December 2026 - S
- "Refer to the Snowflake Service Consumption Table for each function's cost in credits per million tokens." - same page - S
- "both input and output tokens are billable." (text generation); embeddings: "only input tokens are counted." - same page - S
- "By default, the CORTEX_USER role is granted to the PUBLIC role." - Privileges and model access - https://docs.snowflake.com/en/user-guide/snowflake-cortex/aisql-privileges-and-access - read 7 December 2026 - S
- "By default, the USE AI FUNCTIONS privilege is granted to the PUBLIC role." - same page - S
- "AI_FUNCTIONS_USER role is not granted to the PUBLIC role by default." - same page - S

### Regions and cross-region inference

- "The CORTEX_ENABLED_CROSS_REGION parameter can only be set at the account level, not at the user or session levels." - Cross-region inference - https://docs.snowflake.com/en/user-guide/snowflake-cortex/cross-region-inference - read 7 December 2026 - S
- "Only the ACCOUNTADMIN role can modify this parameter using the ALTER ACCOUNT command." - same page - S
- "New organizations created after March 9, 2026 use ANY_REGION." - same page - S
- "Other commercial accounts in supported regions inherit a same-cloud geography value such as AWS_US or AZURE_EU." - same page - S

### Cortex Search, Cortex Analyst, Snowflake Intelligence / CoWork

- "Cortex Search enables low-latency, high-quality "fuzzy" search over your Snowflake data." - Cortex Search - https://docs.snowflake.com/en/user-guide/snowflake-cortex/cortex-search/cortex-search-overview - read 7 December 2026 - S
- "a hybrid (vector and keyword) search engine on your text data in minutes" - same page - S
- "With Cortex Analyst, business users can ask questions in natural language and receive direct answers without writing SQL." - Cortex Analyst - https://docs.snowflake.com/en/user-guide/snowflake-cortex/cortex-analyst - read 7 December 2026 - S
- "Semantic Views are schema-level objects that define business concepts, metrics, and relationships." (recommended; YAML semantic model on a stage still supported) - Cortex Analyst - https://docs.snowflake.com/en/user-guide/snowflake-cortex/cortex-analyst - read 7 December 2026 - S
- "Snowflake CoWork is a ready-to-use agentic application with an intuitive, conversational interface" - docs page at the Snowflake Intelligence URL - https://docs.snowflake.com/en/user-guide/snowflake-cortex/snowflake-intelligence - read 7 December 2026 - S
- "Snowflake CoWork on iOS is generally available." / "Android support is in Public Preview." - same page - S (no overall GA date stated)
- Snowflake Intelligence renamed Snowflake CoWork at Summit, June 2026 (one report says June 2, 2026); Cortex Code renamed Snowflake CoCo - R (search results: snowflake.com/en/product/snowflake-cowork/, itbrief.com.au, cxotoday.com, cio.com; snowflake.com product page returned 403)

---

## 7. Build-alongs

Quickstarts now redirect: https://quickstarts.snowflake.com/ -> 301 -> https://www.snowflake.com/en/developers/guides/ (S, read 7 December 2026). The snowflake.com guide pages returned 403 to the fetch tool, so titles and URLs below are R (search results, 7 December 2026).

- Zero to Snowflake - https://www.snowflake.com/en/developers/guides/zero-to-snowflake/ - R
- Tasty Bytes - Zero to Snowflake - Semi-Structured Data - https://www.snowflake.com/en/developers/guides/tasty-bytes-zero-to-snowflake-semi-structured-data/ - R
- Tasty Bytes - Zero to Snowflake - Governance with Snowflake Horizon - https://www.snowflake.com/en/developers/guides/tasty-bytes-zero-to-snowflake-governance-with-horizon/ - R
- Tasty Bytes - Zero to Snowflake - Cost Management - https://www.snowflake.com/en/developers/guides/tasty-bytes-zero-to-snowflake-cost-management/ - R
- Intro to Data Engineering with Snowpark Python - https://www.snowflake.com/en/developers/guides/data-engineering-with-snowpark-python-intro/ - R
- Data Engineering Pipelines with Snowpark Python - https://www.snowflake.com/en/developers/guides/data-engineering-pipelines-with-snowpark-python/ - R
- Getting Started with Data Engineering using Snowflake Notebooks - https://www.snowflake.com/en/developers/guides/data-engineering-with-notebooks/ - R
- Getting Started with Cortex AI Functions - https://www.snowflake.com/en/developers/guides/getting-started-with-cortex-aisql/ - R
- Getting Started with Cortex Analyst: Augment BI with AI - https://www.snowflake.com/en/developers/guides/getting-started-with-cortex-analyst/ - R
- Getting Started with Cortex Agents - https://www.snowflake.com/en/developers/guides/getting-started-with-cortex-agents/ - R
- Getting Started with Snowflake CoWork (old slug getting-started-with-snowflake-intelligence) - https://www.snowflake.com/en/developers/guides/getting-started-with-snowflake-intelligence/ - R

### Snowflake University Hands-On Essentials

- Hands-On Essentials Track - https://learn.snowflake.com/en/pages/hands-on-essentials-track - read 7 December 2026 - S
  - Badge 1: Data Warehousing Workshop
  - Badge 2: Collab, Marketplace & Cost Estimation Workshop
  - Badge 3: Data Application Builders Workshop
  - Badge 4: Data Lake Workshop
  - Badge 5: Data Engineering Workshop
  - Badge 6: Data Science Workshop
  - "The courses in this track are free, and many of the badges are also free!"
- Badge 2 called "Data Sharing" in a Snowflake blog post - R (search result, snowflake.com/en/blog/learn-snowflake-with-free-hands-on-workshops/)

---

## 8. Data clean rooms

- "A Snowflake Data Clean Room is a native solution to build, connect, and use data clean rooms easily in Snowflake." (page labelled Generally Available) - About Snowflake Data Clean Rooms - https://docs.snowflake.com/en/user-guide/cleanrooms/about - read 7 December 2026 - S
- New "Collaboration" clean room architecture via the Collaboration API; legacy Provider/Consumer clean rooms: no new ones in the web UI from 2026-10-01, inaccessible from 2027-06-01 - R (search-result summary of docs.snowflake.com cleanrooms pages; the dates were not found on the pages read)

---

## Renames and fast-moving (as read 7 December 2026)

- Snowflake Intelligence -> Snowflake CoWork (June 2026 Summit; docs page at the old URL now titled CoWork). Cortex Code -> Snowflake CoCo (R).
- SNOWFLAKE.CORTEX.COMPLETE / SUMMARIZE / SENTIMENT / TRANSLATE / CLASSIFY_TEXT / EXTRACT_ANSWER / EMBED_TEXT_* -> AI_COMPLETE / AI_SUMMARIZE / AI_SENTIMENT / AI_TRANSLATE / AI_CLASSIFY / AI_EXTRACT / AI_EMBED. Legacy COMPLETE "will be deprecated by the end of 2026"; 2026_08 bundle removes legacy functions in inactive accounts.
- Product page name: "Cortex AI Functions" (formerly "Cortex AISQL", still visible in an older search-result title).
- New AI_FUNCTIONS_USER database role alongside SNOWFLAKE.CORTEX_USER; USE AI FUNCTIONS account privilege.
- CORTEX_ENABLED_CROSS_REGION default ANY_REGION for orgs created after March 9, 2026.
- Snowflake Notebooks -> "Legacy Notebooks"; Notebooks in Workspaces is the successor.
- Snowpipe billing: credits per GB, no per-file fee (BC/VPS from August 1, 2025; Standard/Enterprise from December 8, 2025).
- VARIANT max 128 MB uncompressed (older material says 16 MB).
- quickstarts.snowflake.com -> snowflake.com/en/developers/guides/.
- Data Clean Rooms: Collaboration architecture replacing Provider/Consumer (R).
- snowflake-snowpark-python 1.59.0 (December 1, 2026), Python >=3.10, <3.15.

## Could not read

- Date or bundle of the VARIANT 16 MB -> 128 MB change (not on the data type page).
- Snowpipe per-GB credit rate in the Service Consumption Table itself (only reported 0.0037 via release note reference).
- Per-function AI credit rates (Service Consumption Table PDF not read).
- Regional availability table for each AI function (aisql-regional-availability page not read).
- snowflake.com product and guide pages (403 to the fetch tool): Snowflake Intelligence/CoWork product page, all developer guide pages.
- Data Clean Rooms end-of-life notice page with the 2026-10-01 / 2027-06-01 dates.
- Snowflake CoWork overall GA date.
- Search optimization page does not use the word "serverless"; warehouse cache page does not say "SSD".
