# Platform sources - learn-snowflake-with-phoebe

Researched 7 December 2026 from docs.snowflake.com. Tier S = read verbatim at the primary source this session. Tier R = reported (paraphrase or secondary summary, source named). Quotes were extracted through a page-reading tool; spot-check any quote before it goes on a slide.

## A. Architecture

A1. "Snowflake's architecture is a hybrid of traditional shared-disk and shared-nothing database architectures."
- Snowflake key concepts and architecture - https://docs.snowflake.com/en/user-guide/intro-key-concepts - read 7 December 2026 - S

A2. "Snowflake's unique architecture has the following key layers:" (the page names them Database storage, Compute, Cloud services; current docs say "Compute", not "Query processing")
- Snowflake key concepts and architecture - https://docs.snowflake.com/en/user-guide/intro-key-concepts - read 7 December 2026 - S (layer names R: read via summary)

A3. "All data in Snowflake tables is automatically divided into micro-partitions, which are contiguous units of storage."
- Snowflake key concepts and architecture - https://docs.snowflake.com/en/user-guide/intro-key-concepts - read 7 December 2026 - S

A4. Loaded data is reorganized "into its internally optimized, compressed, columnar format."
- Snowflake key concepts and architecture - https://docs.snowflake.com/en/user-guide/intro-key-concepts - read 7 December 2026 - S

A5. "A virtual warehouse is a cluster of compute resources in Snowflake."
- Snowflake key concepts and architecture - https://docs.snowflake.com/en/user-guide/intro-key-concepts - read 7 December 2026 - S

A6. Cloud services: "Services managed in this layer include the following:" - "Security, authentication, and access control"; "Infrastructure management with cloud platforms"; "Query parsing and optimization"; "Metadata management, including the SNOWFLAKE database and the Snowflake Information Schema"
- Snowflake key concepts and architecture - https://docs.snowflake.com/en/user-guide/intro-key-concepts - read 7 December 2026 - S

A7. "A Snowflake account can be hosted on any of the following cloud platforms:" (Amazon Web Services, Google Cloud, Microsoft Azure)
- Supported cloud platforms - https://docs.snowflake.com/en/user-guide/intro-cloud-platforms - read 7 December 2026 - S

A8. "On each platform, Snowflake provides one or more regions where the account is provisioned."
- Supported cloud platforms - https://docs.snowflake.com/en/user-guide/intro-cloud-platforms - read 7 December 2026 - S

A9. "The cloud platform you choose for each Snowflake account is completely independent from your other Snowflake accounts."
- Supported cloud platforms - https://docs.snowflake.com/en/user-guide/intro-cloud-platforms - read 7 December 2026 - S
- Note: the page does not say in one sentence "an account lives in one cloud and one region". Teach it as an inference from A8 + A9, or mark it R.

A10. Object hierarchy: "Every securable object resides within a logical container in a hierarchy of containers." / "The top-most container is the customer organization." / "All databases for your Snowflake account are contained in the account object." / "Securable objects such as tables, views, functions, and stages are contained in a schema object"
- Overview of Access Control - https://docs.snowflake.com/en/user-guide/security-access-control-overview - read 7 December 2026 - S

## B. Editions

B1. Standard: "Standard Edition is our introductory level offering, providing full, unlimited access to all of Snowflake's standard features"
B2. Enterprise: "Enterprise Edition provides all the features and services of Standard Edition, with additional features" (sentence continues; truncated by reader)
B3. Business Critical: "Business Critical Edition, formerly known as Enterprise for Sensitive Data (ESD), offers even higher levels of data" (continues: protection; truncated)
B4. VPS: "Virtual Private Snowflake offers our highest level of security for organizations that have the strictest requirements"
- All four: Snowflake editions - https://docs.snowflake.com/en/user-guide/intro-editions - read 7 December 2026 - S

## C. Time Travel and Fail-safe

C1. "The standard retention period is 1 day (24 hours) and is automatically enabled for all Snowflake accounts"
- Understanding & using Time Travel - https://docs.snowflake.com/en/user-guide/data-time-travel - read 7 December 2026 - S

C2. Enterprise and higher: "permanent databases, schemas, and tables can be set to any value from 0 up to 90 days."
- Understanding & using Time Travel - https://docs.snowflake.com/en/user-guide/data-time-travel - read 7 December 2026 - S

C3. Retention table, Standard row: "Standard | 0 or 1 day (default) | 0 or 1 day (default) | 1 day" (max 1 day on Standard)
- Understanding & using Time Travel - https://docs.snowflake.com/en/user-guide/data-time-travel - read 7 December 2026 - S

C4. Enterprise row: "0 to 90 days | 0 or 1 day (default) | 90 days (permanent); 1 day (transient/temporary)"
- Understanding & using Time Travel - https://docs.snowflake.com/en/user-guide/data-time-travel - read 7 December 2026 - S

C5. Transient and temporary retention: "0 or 1 (default is 1)"
- Working with Temporary and Transient Tables - https://docs.snowflake.com/en/user-guide/tables-temp-transient - read 7 December 2026 - S

C6. Parameters: "DATA_RETENTION_TIME_IN_DAYS object parameter" and "MIN_DATA_RETENTION_TIME_IN_DAYS account parameter"
- Understanding & using Time Travel - https://docs.snowflake.com/en/user-guide/data-time-travel - read 7 December 2026 - S

C7. "AT | BEFORE clause which can be specified in SELECT statements and CREATE ... CLONE commands" - parameters TIMESTAMP, "OFFSET (time difference in seconds from the present time)", "STATEMENT (query ID for statement)"
- Understanding & using Time Travel - https://docs.snowflake.com/en/user-guide/data-time-travel - read 7 December 2026 - S

C8. "UNDROP <object>" - the page lists tables, schemas, databases, accounts, external volumes and tags as undroppable.
- Understanding & using Time Travel - https://docs.snowflake.com/en/user-guide/data-time-travel - read 7 December 2026 - S (object list R, read via summary)

C9. "When the retention period ends for an object, the historical data is moved into Snowflake Fail-safe"
- Understanding & using Time Travel - https://docs.snowflake.com/en/user-guide/data-time-travel - read 7 December 2026 - S

C10. Fail-safe is a "(non-configurable) 7-day period during which historical data may be recoverable by Snowflake."
- Understanding and viewing Fail-safe - https://docs.snowflake.com/en/user-guide/data-failsafe - read 7 December 2026 - S

C11. Fail-safe is "not provided as a means for accessing historical data" after Time Travel ends.
- Understanding and viewing Fail-safe - https://docs.snowflake.com/en/user-guide/data-failsafe - read 7 December 2026 - S

C12. For use "only by Snowflake to recover data"; to request recovery, "open a case with Snowflake Support."
- Understanding and viewing Fail-safe - https://docs.snowflake.com/en/user-guide/data-failsafe - read 7 December 2026 - S

C13. Fail-safe recovery "uses Snowflake-managed serverless compute." "Standard serverless compute billing applies." (FAILSAFE_RECOVERY service type in METERING_HISTORY)
- Understanding and viewing Fail-safe - https://docs.snowflake.com/en/user-guide/data-failsafe - read 7 December 2026 - S

C14. "Transient and temporary tables have no Fail-safe period."
- Working with Temporary and Transient Tables - https://docs.snowflake.com/en/user-guide/tables-temp-transient - read 7 December 2026 - S

C15. "The fees are calculated for each 24-hour period (that is, 1 day) from the time that the data changed."
- Storage costs for Time Travel and Fail-safe - https://docs.snowflake.com/en/user-guide/data-cdp-storage-costs - read 7 December 2026 - S

C16. "Snowflake only maintains full copies of tables when tables are dropped or truncated." (otherwise only changed/deleted rows are kept)
- Storage costs for Time Travel and Fail-safe - https://docs.snowflake.com/en/user-guide/data-cdp-storage-costs - read 7 December 2026 - S

C17. Same page advises transient/temporary tables to cap historical cost at 1 day and avoid Fail-safe charges; keep long-lived fact tables permanent.
- Storage costs for Time Travel and Fail-safe - https://docs.snowflake.com/en/user-guide/data-cdp-storage-costs - read 7 December 2026 - R (paraphrase of page)

## D. Zero-copy cloning

D1. CREATE ... CLONE is "primarily used for creating zero-copy clones of databases, schemas, and tables."
- CREATE ... CLONE - https://docs.snowflake.com/en/sql-reference/sql/create-clone - read 7 December 2026 - S

D2. "A clone is writable and is independent of its source."
- CREATE ... CLONE - https://docs.snowflake.com/en/sql-reference/sql/create-clone - read 7 December 2026 - S

D3. "A clone does not contribute to the overall data storage for the object until operations are performed on the clone"
- CREATE ... CLONE - https://docs.snowflake.com/en/sql-reference/sql/create-clone - read 7 December 2026 - S

D4. "the clone utilizes no data storage because it shares all the existing micro-partitions" / "Each change to the clone results in new micro-partitions that are owned exclusively by the clone."
- Data storage considerations - https://docs.snowflake.com/en/user-guide/tables-storage-considerations - read 7 December 2026 - S

D5. Syntax: "CREATE [ OR REPLACE ] TABLE [ IF NOT EXISTS ] <object_name> CLONE <source_object_name>" plus "{ AT | BEFORE } ( { TIMESTAMP => <timestamp> | OFFSET => <time_difference> | STATEMENT => <id> } )"
- CREATE ... CLONE - https://docs.snowflake.com/en/sql-reference/sql/create-clone - read 7 December 2026 - S

D6. "The clone of the container itself (database or schema) doesn't inherit the privileges granted on the source container." Privileges on child objects are carried over.
- Cloning considerations - https://docs.snowflake.com/en/user-guide/object-clone - read 7 December 2026 - S (child-object half R, read via summary)

D7. With COPY GRANTS, "the new object inherits any explicit access privileges granted on the original table." (for CREATE TABLE ... CLONE, all grants except OWNERSHIP)
- CREATE ... CLONE - https://docs.snowflake.com/en/sql-reference/sql/create-clone - read 7 December 2026 - S (OWNERSHIP exception R, from Cloning considerations summary)

D8. Cloning a database or schema clones its contents: "Cloning a schema results in the cloning of all policies within the schema."
- Cloning considerations - https://docs.snowflake.com/en/user-guide/object-clone - read 7 December 2026 - S
- Note: the exact phrase "does not copy data" was NOT found verbatim; use D1, D3, D4 instead. Hybrid tables are an exception: cloning a database with hybrid tables incurs extra storage (Data storage considerations, R).

## E. Governance: masking, row access, tags, Horizon

E1. "Dynamic Data Masking is a Column-level Security feature that uses masking policies to selectively mask plain-text data"
- Understanding Dynamic Data Masking - https://docs.snowflake.com/en/user-guide/security-column-ddm-intro - read 7 December 2026 - S

E2. "This feature requires Enterprise Edition (or higher)." (masking)
- Understanding Dynamic Data Masking - https://docs.snowflake.com/en/user-guide/security-column-ddm-intro - read 7 December 2026 - S

E3. Example (code, verbatim from docs):
```sql
CREATE OR REPLACE MASKING POLICY email_mask AS (val string) RETURNS string ->
  CASE
    WHEN CURRENT_ROLE() IN ('ANALYST') THEN val
    ELSE '*********'
  END;

ALTER TABLE IF EXISTS user_info MODIFY COLUMN email SET MASKING POLICY email_mask;
```
- Using Dynamic Data Masking - https://docs.snowflake.com/en/user-guide/security-column-ddm-use - read 7 December 2026 - S
- IS_ROLE_IN_SESSION: no example on this page - see "Could not read".

E4. "A row access policy is a schema-level object that determines whether a given row in a table or view can be viewed"
- Understanding row access policies - https://docs.snowflake.com/en/user-guide/security-row-intro - read 7 December 2026 - S

E5. "This feature requires Enterprise Edition (or higher)." (row access policies)
- Understanding row access policies - https://docs.snowflake.com/en/user-guide/security-row-intro - read 7 December 2026 - S

E6. "A row access policy condition can reference a mapping table to filter the query result set"
- Understanding row access policies - https://docs.snowflake.com/en/user-guide/security-row-intro - read 7 December 2026 - S

E7. Example (code, verbatim from docs):
```sql
CREATE OR REPLACE ROW ACCESS POLICY rap_it
AS (empl_id varchar) RETURNS BOOLEAN ->
  'it_admin' = current_role()
;
ALTER TABLE t1 ADD ROW ACCESS POLICY rap_t1 ON (empl_id);
```
- Understanding row access policies - https://docs.snowflake.com/en/user-guide/security-row-intro - read 7 December 2026 - S

E8. "A tag is a schema-level object that can be assigned to another Snowflake object."
- Introduction to object tagging - https://docs.snowflake.com/en/user-guide/object-tagging/introduction - read 7 December 2026 - S

E9. Creating and setting tags works on all editions; tag propagation and tag-based masking policies need Enterprise or higher. Tag-based masking = attach a masking policy to a tag, set the tag on a table/column, matching columns are protected.
- Introduction to object tagging - https://docs.snowflake.com/en/user-guide/object-tagging/introduction - read 7 December 2026 - R (paraphrase); editions page corroborates: "Some tagging features require Enterprise Edition or higher." (Snowflake editions - https://docs.snowflake.com/en/user-guide/intro-editions - S)

E10. Horizon Catalog is "the agentic catalog for all your data, whether it is inside or outside of Snowflake."
- Snowflake Horizon Catalog - https://docs.snowflake.com/en/user-guide/snowflake-horizon - read 7 December 2026 - S

E11. The page covers governance (policies enforced in the query engine; "Horizon Context" as the governed context layer), discovery (semantic views, lineage, Internal Marketplace), security (RBAC, masking, row access, access history, Trust Center), privacy (sensitive data classification, AI Guardrails for PII/PHI) and interoperability (Iceberg, Iceberg REST Catalog API, catalog-linked databases). Compliance is not called out as a separate pillar.
- Snowflake Horizon Catalog - https://docs.snowflake.com/en/user-guide/snowflake-horizon - read 7 December 2026 - R (summary of page)

## F. Secure Data Sharing, listings, clean rooms

F1. "With Secure Data Sharing, no actual data is copied or transferred between accounts."
- About Secure Data Sharing - https://docs.snowflake.com/en/user-guide/data-sharing-intro - read 7 December 2026 - S

F2. "The only charges to consumers are for the compute resources" (used to query shared data; no storage charge to consumer)
- About Secure Data Sharing - https://docs.snowflake.com/en/user-guide/data-sharing-intro - read 7 December 2026 - S
- Provider pays storage: implied (data stays in provider account), not quoted verbatim - R.

F3. "Shares are named Snowflake objects that encapsulate all of the information required to share a database."
- About Secure Data Sharing - https://docs.snowflake.com/en/user-guide/data-sharing-intro - read 7 December 2026 - S

F4. "Option 1: Grant privileges on objects to a share via a database role." (Option 2: grant directly to the share)
- About Secure Data Sharing - https://docs.snowflake.com/en/user-guide/data-sharing-intro - read 7 December 2026 - S

F5. Secure views are shareable; non-secure views only in shares created with SECURE_OBJECTS_ONLY = FALSE.
- About Secure Data Sharing - https://docs.snowflake.com/en/user-guide/data-sharing-intro - read 7 December 2026 - R (paraphrase)

F6. "A direct share works only with accounts in the same region."
- About Secure Data Sharing - https://docs.snowflake.com/en/user-guide/data-sharing-intro - read 7 December 2026 - S

F7. "Replication is supported across regions and across cloud platforms."
- Introduction to replication and failover across multiple accounts - https://docs.snowflake.com/en/user-guide/account-replication-intro - read 7 December 2026 - S

F8. Auto-fulfillment lets providers "automatically replicate your data product to other Snowflake regions without having to manually replicate data." / "When you make a data product available in other regions, you incur additional costs."
- Auto-fulfillment for listings - https://docs.snowflake.com/en/collaboration/provider-listings-auto-fulfillment - read 7 December 2026 - S

F9. Auto-fulfillment "incurs usage costs in the same way that regular usage of Snowflake does" and "you still incur costs associated with transferring and storing your data product in other Snowflake regions." (compute, storage, egress; billed to provider via a secure share area per region)
- Auto-fulfillment costs - https://docs.snowflake.com/en/collaboration/provider-understand-cost-auto-fulfillment - read 7 December 2026 - S (breakdown R)

F10. "Each reader account belongs to the provider account that created it" / "The reader account is owned and paid for by your provider account."
- About Secure Data Sharing - https://docs.snowflake.com/en/user-guide/data-sharing-intro - read 7 December 2026 - S

F11. "The provider account pays for all credits consumed by warehouses in the reader account." / "a reader account can only consume data from the provider account that created it."
- Create and manage reader accounts - https://docs.snowflake.com/en/user-guide/data-sharing-reader-create - read 7 December 2026 - S

F12. "A listing is an enhanced method of Secure Data Sharing and uses the same provider and consumer model."
- About listings - https://docs.snowflake.com/en/collaboration/collaboration-listings-about - read 7 December 2026 - S

F13. Private: "Privately, available only to specific consumers." Public: "Publicly, visible on the Snowflake Marketplace."
- About listings - https://docs.snowflake.com/en/collaboration/collaboration-listings-about - read 7 December 2026 - S

F14. Clean rooms: "A collaboration contains resources, including data offerings, templates, and code specs." Status banner: "Feature - Generally Available". Collaborations are defined by a YAML spec naming participants and roles.
- Overview of Snowflake Data Clean Rooms - https://docs.snowflake.com/en/user-guide/cleanrooms/introduction - read 7 December 2026 - S (YAML detail R)

F15. "Data Providers must use Snowflake Enterprise Edition." Not available in government or VPS deployments or trial accounts; legacy Provider & Consumer clean rooms sit under an "End-of-life notice" in the docs navigation.
- Overview of Snowflake Data Clean Rooms - https://docs.snowflake.com/en/user-guide/cleanrooms/introduction - read 7 December 2026 - S (first sentence); availability and EOL R

## G. Edition requirements (one line each)

- Dynamic data masking (column-level security): Enterprise or higher - E2 - S
- Row access policies ("Row-level Security"): Enterprise or higher - E5 - S
- Object tags: all editions; tag-based masking and tag propagation Enterprise or higher - E9 - R/S
- Time Travel up to 90 days ("Extended Time Travel"): Enterprise or higher - C2, editions page - S
- Multi-cluster warehouses: Enterprise or higher - Snowflake editions - https://docs.snowflake.com/en/user-guide/intro-editions - read 7 December 2026 - R (read via summary, no verbatim sentence captured)
- Clean room data providers: Enterprise - F15 - S

## Renames and fast-moving

- Architecture middle layer: docs now say "Compute" (virtual warehouses); older material says "Query processing".
- Snowflake Horizon is now titled "Snowflake Horizon Catalog", pitched as an "agentic catalog" with "Horizon Context" and AI Guardrails. URL still /snowflake-horizon. The page itself states no rename date.
- Data Clean Rooms: new collaboration model (YAML specs, data offerings, templates) is GA; legacy Provider & Consumer clean rooms carry an end-of-life notice. Check the EOL date before teaching.
- Business Critical was "formerly known as Enterprise for Sensitive Data (ESD)".
- Cross-region sharing: Snowflake steers providers to listings with Cross-Cloud Auto-Fulfillment rather than manual replication; default 10 TB product size limit and Egress Cost Optimizer reported in search results (R).
- Fail-safe recovery is now billed as serverless compute (FAILSAFE_RECOVERY service type).
- UNDROP now also covers accounts, external volumes and tags.

## Could not read

- A single verbatim sentence "an account is tied to one cloud platform and one region" - not on Supported cloud platforms page.
- The phrase "does not copy data" for cloning - not found verbatim; used "zero-copy" and storage quotes instead.
- A CREATE MASKING POLICY example using IS_ROLE_IN_SESSION - not on the pages read (check CREATE MASKING POLICY reference page).
- Verbatim sentence that the provider pays storage for shared data.
- Verbatim edition-page sentence for multi-cluster warehouses (fact read, wording not captured).
- Separate "Overview of object hierarchy" / "Database, schema and share DDL" pages - not fetched; used Overview of Access Control instead.
- Legacy clean rooms end-of-life date.
- https://docs.snowflake.com/en/collaboration/provider-listings-auto-fulfillment-costs returned 404 (correct page is provider-understand-cost-auto-fulfillment, used above).
