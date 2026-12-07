# Sources: access control (roles, grants, ownership, secondary roles, future grants)

Researched 7 December 2026 for the role-and-grant resolver engine. All pages read on docs.snowflake.com.

Tier key:
- S = quoted from the primary page, read at source on 7 December 2026.
- R = reported: the page was read, but the fetch tool returned a paraphrase, not verbatim words (or the text came from a search-result excerpt). Use the fact, do not put the wording on a page as a quote.

Method note: pages were read through a fetch tool that returns fragments of at most ~25 words, so long sentences appear as two consecutive fragments.

Page key (cited by short name below):
- [OV] "Overview of Access Control" - https://docs.snowflake.com/en/user-guide/security-access-control-overview
- [BP] "Access control best practices" (the old "Access control considerations" URL now carries this H1) - https://docs.snowflake.com/en/user-guide/security-access-control-considerations
- [CF] "Configuring access control" - https://docs.snowflake.com/en/user-guide/security-access-control-configure
- [PR] "Access control privileges" - https://docs.snowflake.com/en/user-guide/security-access-control-privileges
- [GP] "GRANT <privileges> ... TO ROLE" - https://docs.snowflake.com/en/sql-reference/sql/grant-privilege
- [GR] "GRANT ROLE" - https://docs.snowflake.com/en/sql-reference/sql/grant-role
- [GO] "GRANT OWNERSHIP" - https://docs.snowflake.com/en/sql-reference/sql/grant-ownership
- [GDR] "GRANT DATABASE ROLE" - https://docs.snowflake.com/en/sql-reference/sql/grant-database-role
- [USR] "USE SECONDARY ROLES" - https://docs.snowflake.com/en/sql-reference/sql/use-secondary-roles
- [CU] "CREATE USER" - https://docs.snowflake.com/en/sql-reference/sql/create-user
- [SG] "SHOW GRANTS" - https://docs.snowflake.com/en/sql-reference/sql/show-grants
- [SDB] "SNOWFLAKE database roles" - https://docs.snowflake.com/en/sql-reference/snowflake-db-roles
- [B1692] "Default value of DEFAULT_SECONDARY_ROLES object property on users changed to ('ALL')" - https://docs.snowflake.com/en/release-notes/bcr-bundles/2024_08/bcr-1692
- [B08] "2024_08 Bundle" - https://docs.snowflake.com/en/release-notes/bcr-bundles/2024_08_bundle
- [B2438] "User grants: Privileges granted to a user apply regardless of secondary roles (Disabled by default)" - https://docs.snowflake.com/en/release-notes/bcr-bundles/2026_08/bcr-2438
- [CLS] "Understanding Column-level Security" - https://docs.snowflake.com/en/user-guide/security-column-intro
- [DT] "Dynamic table access control" - https://docs.snowflake.com/en/user-guide/dynamic-tables/privileges

Every citation below is "read 7 December 2026".

---

## 1. DAC, RBAC and the core nouns

- F1.1 DAC: "Each object has an owner, who can in turn grant access to that object." - Overview of Access Control, https://docs.snowflake.com/en/user-guide/security-access-control-overview, read 7 December 2026, S
- F1.2 RBAC: "Access privileges are assigned to roles, which are in turn assigned to users." - Overview of Access Control, https://docs.snowflake.com/en/user-guide/security-access-control-overview, read 7 December 2026, S
- F1.3 Securable object: "An entity to which access can be granted. Unless allowed by a grant, access is denied." - Overview of Access Control, https://docs.snowflake.com/en/user-guide/security-access-control-overview, read 7 December 2026, S
- F1.4 Role: "An entity to which privileges can be granted." - Overview of Access Control, https://docs.snowflake.com/en/user-guide/security-access-control-overview, read 7 December 2026, S
- F1.5 Privilege: "A defined level of access to an object." - Overview of Access Control, https://docs.snowflake.com/en/user-guide/security-access-control-overview, read 7 December 2026, S
- F1.6 User: "A user identity recognized by Snowflake, whether associated with a person or service." - Overview of Access Control, https://docs.snowflake.com/en/user-guide/security-access-control-overview, read 7 December 2026, S
- F1.7 Owner: "To own an object means that a role has the OWNERSHIP privilege on the object." - Overview of Access Control, https://docs.snowflake.com/en/user-guide/security-access-control-overview, read 7 December 2026, S
- F1.8 Single owning role: "Each securable object is owned by a single role, which by default is the role used to create the object." - Overview of Access Control, https://docs.snowflake.com/en/user-guide/security-access-control-overview, read 7 December 2026, S
  - Note: the exact phrase "each securable object has an owner" was NOT found; F1.1 and F1.8 are the current wordings.

## 2. System-defined roles and recommendations

- F2.1 ORGADMIN: "Role that uses a regular account to manage operations at the organization level." - Overview of Access Control, https://docs.snowflake.com/en/user-guide/security-access-control-overview, read 7 December 2026, S
- F2.2 ORGADMIN is being phased out in favour of GLOBALORGADMIN (page wording paraphrased by fetch tool). - Overview of Access Control, https://docs.snowflake.com/en/user-guide/security-access-control-overview, read 7 December 2026, R
- F2.3 GLOBALORGADMIN: "Role that performs organization-level tasks such as managing the lifecycle of accounts" - Overview of Access Control, https://docs.snowflake.com/en/user-guide/security-access-control-overview, read 7 December 2026, S. It exists only in the organization account (paraphrase), R.
- F2.4 ACCOUNTADMIN: "Role that encapsulates the SYSADMIN and SECURITYADMIN system-defined roles." - Overview of Access Control, https://docs.snowflake.com/en/user-guide/security-access-control-overview, read 7 December 2026, S
- F2.5 SECURITYADMIN: "Role that can manage any object grant globally, as well as create, monitor, and manage users and roles." - Overview of Access Control, https://docs.snowflake.com/en/user-guide/security-access-control-overview, read 7 December 2026, S
- F2.6 SECURITYADMIN and MANAGE GRANTS: "Is granted the MANAGE GRANTS security privilege to be able to modify any grant, including revoking it." - Overview of Access Control, https://docs.snowflake.com/en/user-guide/security-access-control-overview, read 7 December 2026, S
- F2.7 SECURITYADMIN inherits USERADMIN: "Inherits the privileges of the USERADMIN role via the system role hierarchy" - Overview of Access Control, https://docs.snowflake.com/en/user-guide/security-access-control-overview, read 7 December 2026, S
- F2.8 USERADMIN: "Role that is dedicated to user and role management only." and "Is granted the CREATE USER and CREATE ROLE security privileges." - Overview of Access Control, https://docs.snowflake.com/en/user-guide/security-access-control-overview, read 7 December 2026, S
- F2.9 SYSADMIN: "Role that has privileges to create warehouses and databases (and other objects) in an account." - Overview of Access Control, https://docs.snowflake.com/en/user-guide/security-access-control-overview, read 7 December 2026, S
- F2.10 PUBLIC: "Pseudo-role that is automatically granted to every user and every role in your account." - Overview of Access Control, https://docs.snowflake.com/en/user-guide/security-access-control-overview, read 7 December 2026, S
- F2.11 MANAGE GRANTS holders: "Only the SECURITYADMIN and ACCOUNTADMIN system roles have the MANAGE GRANTS privilege." - GRANT <privileges> ... TO ROLE, https://docs.snowflake.com/en/sql-reference/sql/grant-privilege, read 7 December 2026, S
- F2.12 Custom roles under SYSADMIN: "Snowflake recommends creating a hierarchy of custom roles, with the top-most custom role assigned to the system role SYSADMIN" - Overview of Access Control, https://docs.snowflake.com/en/user-guide/security-access-control-overview, read 7 December 2026, S
- F2.13 Consequence if not: "the system administrators cannot manage the objects owned by the role." - Overview of Access Control, https://docs.snowflake.com/en/user-guide/security-access-control-overview, read 7 December 2026, S
- F2.14 "grant the highest-level functional roles in a role hierarchy to the system administrator (SYSADMIN) role" - Access control best practices, https://docs.snowflake.com/en/user-guide/security-access-control-considerations, read 7 December 2026, S
- F2.15 ACCOUNTADMIN few users: "Assign this role only to a select/limited number of people in your organization." - Access control best practices, https://docs.snowflake.com/en/user-guide/security-access-control-considerations, read 7 December 2026, S
- F2.16 At least two: "Assign this role to at least two users." - Access control best practices, https://docs.snowflake.com/en/user-guide/security-access-control-considerations, read 7 December 2026, S
- F2.17 MFA: "All users assigned the ACCOUNTADMIN role should also be required to use multi-factor authentication (MFA) for login" - Access control best practices, https://docs.snowflake.com/en/user-guide/security-access-control-considerations, read 7 December 2026, S
- F2.18 Not default: "do not make ACCOUNTADMIN the default role for any users in the system" - Access control best practices, https://docs.snowflake.com/en/user-guide/security-access-control-considerations, read 7 December 2026, S
- F2.19 Not for objects: "it should not be used to create objects in your account" - Access control best practices, https://docs.snowflake.com/en/user-guide/security-access-control-considerations, read 7 December 2026, S
- F2.20 Setup only: "intended for performing initial setup tasks in the system" - Access control best practices, https://docs.snowflake.com/en/user-guide/security-access-control-considerations, read 7 December 2026, S
- F2.21 Not a superuser: "Note that ACCOUNTADMIN is not a superuser role." followed by "This role only allows viewing and managing objects in the account if this role, or a role lower in a role hierarchy..." (sentence truncated by tool) - Access control best practices, https://docs.snowflake.com/en/user-guide/security-access-control-considerations, read 7 December 2026, S
- F2.22 "By default, not even the ACCOUNTADMIN role can modify or drop objects created by a custom role." - Access control best practices, https://docs.snowflake.com/en/user-guide/security-access-control-considerations, read 7 December 2026, S
- F2.23 SYSADMIN for scripts: "all warehouse and database object operations can be performed using the SYSADMIN role or lower roles in the hierarchy." - Access control best practices, https://docs.snowflake.com/en/user-guide/security-access-control-considerations, read 7 December 2026, S

## 3. Role hierarchy and privilege inheritance

- F3.1 "The privileges associated with a role are inherited by any roles above that role in the hierarchy." - Overview of Access Control, https://docs.snowflake.com/en/user-guide/security-access-control-overview, read 7 December 2026, S (same sentence also on Configuring access control, https://docs.snowflake.com/en/user-guide/security-access-control-configure)
  - Note: the wording is "inherited by any roles above", not "all roles above".
- F3.2 "Privilege inheritance is only possible within a role hierarchy." - Overview of Access Control, https://docs.snowflake.com/en/user-guide/security-access-control-overview, read 7 December 2026, S
- F3.3 "Create a role hierarchy by granting a role to a second role." - Configuring access control, https://docs.snowflake.com/en/user-guide/security-access-control-configure, read 7 December 2026, S
- F3.4 "Granting a role to another role creates a "parent-child" relationship between the roles (also referred to as a role hierarchy)." - GRANT ROLE, https://docs.snowflake.com/en/sql-reference/sql/grant-role, read 7 December 2026, S
- F3.5 "Granting a role to a user enables the user to perform all operations allowed by the role (through the access privileges granted to the role)." - GRANT ROLE, https://docs.snowflake.com/en/sql-reference/sql/grant-role, read 7 December 2026, S
- F3.6 Without WITH GRANT OPTION the recipient role "still inherits the privileges of the granted role" - GRANT ROLE, https://docs.snowflake.com/en/sql-reference/sql/grant-role, read 7 December 2026, S
- F3.7 Worked example: "Role 3 has been granted to Role 2." ... "Role 2 inherits Privilege C." ... "Role 1 inherits Privileges B and C." (User 1 then holds all three privileges, paraphrase) - Overview of Access Control, https://docs.snowflake.com/en/user-guide/security-access-control-overview, read 7 December 2026, S
- F3.8 GRANT ROLE needs OWNERSHIP on the role being granted, or MANAGE GRANTS: "Only the SECURITYADMIN role, or a higher role, has this privilege by default." - GRANT ROLE, https://docs.snowflake.com/en/sql-reference/sql/grant-role, read 7 December 2026, S (first half of this bullet is R paraphrase)

## 4. USAGE on containers and warehouses

- F4.1 "To operate on any object in a schema, a role must have USAGE or any other privilege on the container database and schema." - Configuring access control, https://docs.snowflake.com/en/user-guide/security-access-control-configure, read 7 December 2026, S
- F4.2 "the role must also have USAGE or any other privilege on the parent database and schema." (when granting privileges on schema objects) - GRANT <privileges> ... TO ROLE, https://docs.snowflake.com/en/sql-reference/sql/grant-privilege, read 7 December 2026, S
- F4.3 "users must be granted USAGE or any other privilege on the container database and schema" - Access control best practices, https://docs.snowflake.com/en/user-guide/security-access-control-considerations, read 7 December 2026, S
  - IMPORTANT for the resolver: current docs say "USAGE or any other privilege" on the container, not strictly USAGE. The exact phrase "Operating on a table also requires the USAGE privilege on the parent database and schema" was NOT found; the closest found was "Operating on an interactive table also requires USAGE or any other privilege on the parent database and schema" (Access control privileges, https://docs.snowflake.com/en/user-guide/security-access-control-privileges, via search excerpt, R).
- F4.4 Database role implies database USAGE: "granting a database role to an account role implicitly grants the USAGE privilege on the database" - Access control best practices, https://docs.snowflake.com/en/user-guide/security-access-control-considerations, read 7 December 2026, S
- F4.5 Warehouse USAGE: "Enables using a virtual warehouse and, as a result, executing queries on the warehouse." - Access control privileges, https://docs.snowflake.com/en/user-guide/security-access-control-privileges, read 7 December 2026, S
- F4.6 "Every operation on a dynamic table requires USAGE or any other privilege on the containing database and schema," ... "(for operations that run queries) USAGE on a warehouse." - Dynamic table access control, https://docs.snowflake.com/en/user-guide/dynamic-tables/privileges, read 7 December 2026, S for first fragment; second fragment R (search excerpt)
- F4.7 Database USAGE alone is not enough: "Additional privileges are required to view or take actions on objects in a database." - Access control privileges, https://docs.snowflake.com/en/user-guide/security-access-control-privileges, read 7 December 2026, S

## 5. Ownership

- F5.1 OWNERSHIP: "Grants the ability to drop, alter, and grant or revoke access to an object." - Access control privileges, https://docs.snowflake.com/en/user-guide/security-access-control-privileges, read 7 December 2026, S
- F5.2 Created objects owned by primary role: "When an object is created, its ownership is set to the currently active primary role." - Overview of Access Control, https://docs.snowflake.com/en/user-guide/security-access-control-overview, read 7 December 2026, S
- F5.3 Owners can grant broadly: "Object owners already possess the ability to grant access to any role, including broadly accessible roles such as PUBLIC." - Access control best practices, https://docs.snowflake.com/en/user-guide/security-access-control-considerations, read 7 December 2026, S
- F5.4 Database owner must be an account role: "only an account role can hold the OWNERSHIP privilege on the database itself." - Access control best practices, https://docs.snowflake.com/en/user-guide/security-access-control-considerations, read 7 December 2026, S
- F5.5 MANAGE GRANTS for non-owners: "Enables granting or revoking privileges on objects for which the role is not the owner." - Access control privileges, https://docs.snowflake.com/en/user-guide/security-access-control-privileges, read 7 December 2026, S
- F5.6 GRANT OWNERSHIP is "a special type of privilege"; it moves ownership from one role to another and cannot be revoked; COPY CURRENT GRANTS keeps outbound grants, REVOKE CURRENT GRANTS drops them; with neither option the statement fails if outbound privileges exist; ownership can move to a database role only in the same database; owner or a higher role (or MANAGE GRANTS) can transfer (paraphrase). - GRANT OWNERSHIP, https://docs.snowflake.com/en/sql-reference/sql/grant-ownership, read 7 December 2026, R (only "a special type of privilege" is verbatim)
- F5.7 WITH GRANT OPTION: "If specified, allows the recipient role to grant the privileges to other roles." - GRANT <privileges> ... TO ROLE, https://docs.snowflake.com/en/sql-reference/sql/grant-privilege, read 7 December 2026, S

## 6. Primary and secondary roles

- F6.1 "Every active user session has a current role, also referred to as a primary role." - Overview of Access Control, https://docs.snowflake.com/en/user-guide/security-access-control-overview, read 7 December 2026, S
- F6.2 CREATE RULE: "Authorization to execute CREATE <object> statements comes from the primary role only." - Overview of Access Control, https://docs.snowflake.com/en/user-guide/security-access-control-overview, read 7 December 2026, S
- F6.3 OTHER ACTIONS: "any permission granted to any active primary or secondary role can be used to authorize the action." (for any other SQL action) - Overview of Access Control, https://docs.snowflake.com/en/user-guide/security-access-control-overview, read 7 December 2026, S
  - Note: the wording in the brief ("the primary role ... determines whether the current user has the privileges to execute CREATE <object> statements or any other SQL action") is NOT the current text. F6.2 and F6.3 are.
- F6.4 Same rule on the command page: "Note that authorization to execute CREATE <object> statements to create objects is provided by the primary role." - USE SECONDARY ROLES, https://docs.snowflake.com/en/sql-reference/sql/use-secondary-roles, read 7 December 2026, S
- F6.5 "a session can activate any number of secondary roles at the same time." - Overview of Access Control, https://docs.snowflake.com/en/user-guide/security-access-control-overview, read 7 December 2026, S
- F6.6 Syntax: USE SECONDARY ROLES { ALL | NONE | <role_name> [ , <role_name> ... ] }; examples "USE SECONDARY ROLES ALL;" and "USE SECONDARY ROLES test_role_1, test_role_2;" - USE SECONDARY ROLES, https://docs.snowflake.com/en/sql-reference/sql/use-secondary-roles, read 7 December 2026, S
- F6.7 ALL activates all roles granted to the user and is re-evaluated each statement; NONE means all authorization comes from the primary role; each named role must already be granted or the command fails; a session policy can restrict the active set (paraphrase). - USE SECONDARY ROLES, https://docs.snowflake.com/en/sql-reference/sql/use-secondary-roles, read 7 December 2026, R
- F6.8 Session start: "the user's default role and default secondary roles are activated as the session primary and secondary roles" - Overview of Access Control, https://docs.snowflake.com/en/user-guide/security-access-control-overview, read 7 December 2026, S
- F6.9 DEFAULT_SECONDARY_ROLES values ('ALL') = "All roles that have been granted to the user." and () = "No roles." Default ALL. - CREATE USER, https://docs.snowflake.com/en/sql-reference/sql/create-user, read 7 December 2026, S
- F6.10 ALL grants nothing: "Each role must still be granted explicitly to the user using the GRANT ROLE command" - CREATE USER, https://docs.snowflake.com/en/sql-reference/sql/create-user, read 7 December 2026, S
- F6.11 Default change: before "The default value of the DEFAULT_SECONDARY_ROLES object property on users is NULL." after: default is ('ALL'); users with an explicit value unchanged. - Default value of DEFAULT_SECONDARY_ROLES object property on users changed to ('ALL'), https://docs.snowflake.com/en/release-notes/bcr-bundles/2024_08/bcr-1692, read 7 December 2026, S
- F6.12 Status: 2024_08 bundle is "Generally Enabled" since the 9.7 release (March 2025); introduced 8.38 (October 2024) disabled by default; enabled by default from 9.2 (January-February 2025). - 2024_08 Bundle, https://docs.snowflake.com/en/release-notes/bcr-bundles/2024_08_bundle, read 7 December 2026, S for "Generally Enabled", dates R
- F6.13 Pending change (2026_08 bundle, disabled by default): today "Privileges granted directly to a user were effective only when the session had all secondary roles activated." After: "Those privileges are activated in every session for that user." - User grants: Privileges granted to a user apply regardless of secondary roles (Disabled by default), https://docs.snowflake.com/en/release-notes/bcr-bundles/2026_08/bcr-2438, read 7 December 2026, S

## 7. Future grants

- F7.1 Syntax examples: "GRANT SELECT ON FUTURE TABLES IN DATABASE d1 TO ROLE r1;" and "GRANT INSERT,DELETE ON FUTURE TABLES IN SCHEMA d1.s1 TO ROLE r2;" - Configuring access control, https://docs.snowflake.com/en/user-guide/security-access-control-configure, read 7 December 2026, S
- F7.2 PRECEDENCE (two consecutive fragments of one sentence): "When future grants are defined on the same object type for a database and a schema in the same database," + "the schema-level grants take precedence over the database level grants, and the database level grants are ignored." - Configuring access control, https://docs.snowflake.com/en/user-guide/security-access-control-configure, read 7 December 2026, S
- F7.3 Next sentence: "This behavior applies to privileges on future objects granted to one role or different roles." - Configuring access control, https://docs.snowflake.com/en/user-guide/security-access-control-configure, read 7 December 2026, S
- F7.4 Same rule restated: "the schema-level grants take precedence over the database level grants" and "the database level grants are ignored." - GRANT <privileges> ... TO ROLE, https://docs.snowflake.com/en/sql-reference/sql/grant-privilege, read 7 December 2026, S
- F7.5 New objects only: "Future grants only define the initial set of privileges granted on new objects of a specified type." - Configuring access control, https://docs.snowflake.com/en/user-guide/security-access-control-configure, read 7 December 2026, S
- F7.6 "As new objects are created in the database or schema, the defined privileges are automatically granted to a specified role." - Configuring access control, https://docs.snowflake.com/en/user-guide/security-access-control-configure, read 7 December 2026, S
- F7.7 ON ALL (existing): "Only objects that currently exist within the container are affected." - GRANT <privileges> ... TO ROLE, https://docs.snowflake.com/en/sql-reference/sql/grant-privilege, read 7 December 2026, S
- F7.8 Who can: "The global MANAGE GRANTS privilege is required to grant privileges on future objects in a database." - GRANT <privileges> ... TO ROLE, https://docs.snowflake.com/en/sql-reference/sql/grant-privilege, read 7 December 2026, S
- F7.9 Future ownership grants: existing-object transfers affect only those objects; future grants apply only to objects created after the grant; schema-level future grant beats database-level for the same type (paraphrase). - GRANT OWNERSHIP, https://docs.snowflake.com/en/sql-reference/sql/grant-ownership, read 7 December 2026, R
- F7.10 Listing: SHOW FUTURE GRANTS IN SCHEMA / IN DATABASE list privileges on future objects granted to a role (paraphrase). - SHOW GRANTS, https://docs.snowflake.com/en/sql-reference/sql/show-grants, read 7 December 2026, R

## 8. Managed access schemas

- F8.1 Syntax: "CREATE SCHEMA myschema WITH MANAGED ACCESS;" - Configuring access control, https://docs.snowflake.com/en/user-guide/security-access-control-configure, read 7 December 2026, S
- F8.2 "With managed access schemas, object owners lose the ability to make grant decisions." - Configuring access control, https://docs.snowflake.com/en/user-guide/security-access-control-configure, read 7 December 2026, S
- F8.3 "Only the schema owner (that is, the role with the OWNERSHIP privilege on the schema)" + "a role with the global MANAGE GRANTS privilege can grant privileges on objects in the schema." - GRANT <privileges> ... TO ROLE, https://docs.snowflake.com/en/sql-reference/sql/grant-privilege, read 7 December 2026, S
- F8.4 "Only schema owners or a role with the MANAGE GRANTS privilege can grant privileges on objects in a managed access schema." - Access control best practices, https://docs.snowflake.com/en/user-guide/security-access-control-considerations, read 7 December 2026, S
- F8.5 "Managed access schemas remove the ability for object owners to grant access to other roles or users." - Access control best practices, https://docs.snowflake.com/en/user-guide/security-access-control-considerations, read 7 December 2026, S

## 9. Database roles

- F9.1 Purpose: "To limit SQL actions to a single database, as well as any object in the database," - Overview of Access Control, https://docs.snowflake.com/en/user-guide/security-access-control-overview, read 7 December 2026, S
- F9.2 "Note that database roles cannot be activated directly in a session." - Overview of Access Control, https://docs.snowflake.com/en/user-guide/security-access-control-overview, read 7 December 2026, S
- F9.3 "Grant database roles to account roles, which can be activated in a session." - Overview of Access Control, https://docs.snowflake.com/en/user-guide/security-access-control-overview, read 7 December 2026, S
- F9.4 "Account roles cannot be granted to database roles in a role hierarchy." - Overview of Access Control, https://docs.snowflake.com/en/user-guide/security-access-control-overview, read 7 December 2026, S
- F9.5 Sharing: "If a database role is granted to a share, then no other database roles can be granted to that database role." and "if a database role is granted to another database role, the grantee database role cannot be granted to a share." - Overview of Access Control, https://docs.snowflake.com/en/user-guide/security-access-control-overview, read 7 December 2026, S
- F9.6 GRANT DATABASE ROLE "Assigns a database role to an account role, another database role, or a user." Requires OWNERSHIP on the database role (paraphrase). - GRANT DATABASE ROLE, https://docs.snowflake.com/en/sql-reference/sql/grant-database-role, read 7 December 2026, S (quote) / R (privilege note)
  - Note: this page now lists a USER as a grantee; the Overview page (F9.2/F9.3) still says database roles cannot be activated directly. See uncertain list.
- F9.7 SNOWFLAKE db: "Access to schema objects in the SNOWFLAKE database is controlled by different database roles." - SNOWFLAKE database roles, https://docs.snowflake.com/en/sql-reference/snowflake-db-roles, read 7 December 2026, S
- F9.8 "This SNOWFLAKE.CORTEX_USER database role is used to grant customers access to Snowflake Cortex features." Granted to PUBLIC by default (paraphrase, R). - SNOWFLAKE database roles, https://docs.snowflake.com/en/sql-reference/snowflake-db-roles, read 7 December 2026, S
- F9.9 "The USAGE_VIEWER role provides visibility into historical usage information." Also GOVERNANCE_VIEWER, OBJECT_VIEWER, SECURITY_VIEWER exist. Example: "GRANT DATABASE ROLE OBJECT_VIEWER TO ROLE CAN_VIEWMD;" - SNOWFLAKE database roles, https://docs.snowflake.com/en/sql-reference/snowflake-db-roles, read 7 December 2026, S

## 10. Role activation

- F10.1 "Active roles serve as the source of authorization for any action taken by a user in a session." - Overview of Access Control, https://docs.snowflake.com/en/user-guide/security-access-control-overview, read 7 December 2026, S
- F10.2 "you can execute the USE ROLE or USE SECONDARY ROLES command to change the current primary or secondary roles" - Overview of Access Control, https://docs.snowflake.com/en/user-guide/security-access-control-overview, read 7 December 2026, S
- F10.3 "If no role was specified and a default role has been set for the connecting user, that role becomes the current role." - Overview of Access Control, https://docs.snowflake.com/en/user-guide/security-access-control-overview, read 7 December 2026, S
- F10.4 "The roles must be granted to the user before they can be activated in a session." - Overview of Access Control, https://docs.snowflake.com/en/user-guide/security-access-control-overview, read 7 December 2026, S
- F10.5 DEFAULT_ROLE: "Specifies the primary role that is active by default for the user's session upon login." and "specifying a default role for a user does not grant the role to the user." - CREATE USER, https://docs.snowflake.com/en/sql-reference/sql/create-user, read 7 December 2026, S
- F10.6 "A role grant is evaluated when a session is activated or a job is created, and when the role is used." - GRANT ROLE, https://docs.snowflake.com/en/sql-reference/sql/grant-role, read 7 December 2026, S

## 11. Privilege snippets

All from Access control privileges, https://docs.snowflake.com/en/user-guide/security-access-control-privileges, read 7 December 2026, S unless marked.
- F11.1 Table SELECT: "Enables executing a SELECT statement on a table and classifying a table."
- F11.2 Table INSERT: "Enables executing an INSERT command on a table."
- F11.3 Schema CREATE TABLE: "Enables creating a new table in a schema, including by cloning."
- F11.4 Database CREATE SCHEMA: "Enables creating a new schema in a database, including cloning a schema."
- F11.5 Database USAGE: "Enables using a database, including returning the database details in the SHOW DATABASES command output."
- F11.6 Schema USAGE: "Enables using a schema, including returning the schema details in the SHOW SCHEMAS command output."
- F11.7 Warehouse USAGE: see F4.5.
- F11.8 Warehouse OPERATE: "Enables changing the state of a warehouse (stop, start, suspend, resume)."
- F11.9 Warehouse MODIFY: "Enables altering any properties of a warehouse, including changing its size."
- F11.10 Warehouse MONITOR: "Enables viewing current and past queries executed on a warehouse as well as usage statistics on that warehouse."
- F11.11 IMPORTED PRIVILEGES: "Enables roles other than the owning role to access a shared database; applies only to shared databases."
- F11.12 APPLY MASKING POLICY: "Grants the ability to set a Column-level Security masking policy on a table or view column"
- F11.13 APPLY ROW ACCESS POLICY: "Grants the ability to add and drop a row access policy on a table or view."
- F11.14 CREATE SHARE: "Enables a data provider to create a new share." Notes: "Must be granted by the ACCOUNTADMIN role."
- F11.15 CREATE ROLE: "Enables creating a new role." CREATE USER: "Enables creating a new user."
- F11.16 CREATE DATABASE: "Enables creating a new database." CREATE WAREHOUSE: "Enables creating a new virtual warehouse." Both: "Must be granted by the ACCOUNTADMIN role."

## 12. Worked examples

- F12.1 "CREATE ROLE r1 COMMENT = 'This role has all privileges on schema_1';" then "GRANT ROLE r1 TO ROLE sysadmin;" and optionally "GRANT ROLE r1 TO ROLE sysadmin WITH GRANT OPTION;" - Configuring access control, https://docs.snowflake.com/en/user-guide/security-access-control-configure, read 7 December 2026, S
- F12.2 "GRANT SELECT ON FUTURE TABLES IN SCHEMA d1.s1 TO ROLE read_only;" - Configuring access control, https://docs.snowflake.com/en/user-guide/security-access-control-configure, read 7 December 2026, S
- F12.3 SHOW GRANTS TO ROLE lists direct grants; child-role privileges appear only with INCLUDE HIERARCHY (paraphrase of the HIER_PARENT example). SHOW GRANTS TO USER lists roles granted to the user, excluding PUBLIC. - SHOW GRANTS, https://docs.snowflake.com/en/sql-reference/sql/show-grants, read 7 December 2026, R

## 13. Policies and roles

- F13.1 "The policy conditions can evaluate the user's active primary and secondary roles in a session directly." (via IS_ROLE_IN_SESSION or IS_GRANTED_TO_INVOKER_ROLE) - Understanding Column-level Security, https://docs.snowflake.com/en/user-guide/security-column-intro, read 7 December 2026, S
- F13.2 Example body: "CASE WHEN CURRENT_ROLE() IN ('PAYROLL') THEN val ELSE '******' END;" - Understanding Column-level Security, https://docs.snowflake.com/en/user-guide/security-column-intro, read 7 December 2026, S. Note: CURRENT_ROLE() checks the primary role only, so it ignores hierarchy and secondary roles; IS_ROLE_IN_SESSION is recommended "when role hierarchy and role activation is important" (S, same page).

---

## Rules for the resolver (numbered, each tied to a quote above)

1. Default deny: no grant, no access. (F1.3)
2. Privileges are granted to roles; roles are granted to users or to other roles. (F1.2, F3.4, F3.5)
3. Granting role A to role B makes B the parent; B inherits all of A's privileges, transitively up the hierarchy. Inheritance flows only upward along grants. (F3.1, F3.2, F3.7)
4. PUBLIC is granted to every user and every role, so PUBLIC's privileges are in every effective set. (F2.10)
5. ACCOUNTADMIN contains SYSADMIN and SECURITYADMIN; SECURITYADMIN contains USERADMIN. ACCOUNTADMIN is not a superuser: it sees objects only if their owning role is in its hierarchy (custom roles not rolled up to SYSADMIN are invisible to it). (F2.4, F2.7, F2.21, F2.22, F2.13)
6. USERADMIN holds CREATE USER and CREATE ROLE; SECURITYADMIN (and ACCOUNTADMIN) hold MANAGE GRANTS. (F2.8, F2.6, F2.11)
7. Acting on a schema object needs the object privilege PLUS "USAGE or any other privilege" on both the parent database and the parent schema. (F4.1, F4.2, F4.3)
8. Running a query needs USAGE on a warehouse (OPERATE/MODIFY/MONITOR do not substitute in the docs' wording). (F4.5, F4.6, F11.8-F11.10)
9. Granting a database role to an account role implicitly grants USAGE on that database. (F4.4)
10. The owner (role with OWNERSHIP) can drop, alter, and grant/revoke on the object; MANAGE GRANTS can grant on objects it does not own. (F5.1, F5.5)
11. A created object is owned by the session's PRIMARY role. (F5.2, F1.8)
12. CREATE <object> is authorised by the primary role only (its own plus inherited privileges); every other action may be authorised by the primary role or any active secondary role. (F6.2, F6.3, F6.4)
13. Active secondary roles: ALL = every role granted to the user (re-evaluated per statement); NONE = none; list = those roles, each must already be granted. Default for users with no explicit setting is ('ALL') since bundle 2024_08 (generally enabled March 2025). (F6.6, F6.7, F6.9, F6.11, F6.12)
14. A user can only activate roles granted to them; DEFAULT_ROLE does not grant a role. Database roles can never be the active role; they act only through an account role. (F10.4, F10.5, F9.2, F9.3)
15. Future grants apply only to objects created after the grant; existing objects need GRANT ... ON ALL. (F7.5, F7.6, F7.7)
16. If future grants of the same object type exist at both database and schema level in the same database, the schema-level grants win and the database-level ones are IGNORED for that schema, whether they target the same role or different roles. (F7.2, F7.3, F7.4)
17. Defining future grants in a database needs MANAGE GRANTS. (F7.8)
18. In a managed access schema the object owner cannot grant; only the schema owner or a MANAGE GRANTS role can. (F8.2, F8.3, F8.4)
19. Account roles cannot be granted to database roles; a database role granted to a share cannot have other database roles granted to it. (F9.4, F9.5)
20. Masking policies using CURRENT_ROLE() see the primary role only; IS_ROLE_IN_SESSION sees primary, secondary and inherited roles. (F13.1, F13.2)

## Could not read / uncertain

- The brief's quote "Operating on a table also requires the USAGE privilege on the parent database and schema" was not found; current wording is "USAGE or any other privilege" (F4.1). Only an interactive-table variant was seen, via search excerpt (R).
- The brief's secondary-roles wording ("determines whether ... CREATE <object> statements or any other SQL action") is not the current text; see F6.2 / F6.3.
- "each securable object has an owner" not found verbatim; see F1.1, F1.8.
- No explicit sentence found stating warehouse USAGE is required to run a query; F4.5 says USAGE "Enables ... executing queries", and the dynamic-table "USAGE on a warehouse" fragment came from a search excerpt (R).
- GRANT OWNERSHIP page was returned as paraphrase only (F5.6, F7.9); verify wording before quoting on a course page.
- GRANT DATABASE ROLE now lists "a user" as a grantee, while the Overview says database roles cannot be activated directly. How a database role granted to a user is activated (likely via the user-grants / secondary-roles path in F6.13) was not read.
- BCR-2438 (2026_08 bundle, privileges granted directly to users apply regardless of secondary roles) is disabled by default; its current enablement status on 7 December 2026 was not confirmed.
- BCR-1692 page itself says "remains disabled in 2024_08"; the bundle page says the bundle is Generally Enabled. Treated the bundle page as current.
- SHOW GRANTS INCLUDE HIERARCHY behaviour read as paraphrase (R).
- ORGADMIN phase-out and GLOBALORGADMIN "organization account only" read as paraphrase (R).
- Row access policy interaction with roles not read separately (only APPLY ROW ACCESS POLICY privilege).
