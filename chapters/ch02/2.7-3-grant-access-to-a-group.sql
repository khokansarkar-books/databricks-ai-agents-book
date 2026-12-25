-- Building AI Agents on Databricks (January 2027 edition)
-- 2.7 Hands-on: set up the book's workspace — Step 3 — Grant access to a group
-- As printed in the book. See ERRATA.md for corrections.

GRANT USE CATALOG ON CATALOG handbook TO `support-agents`;
GRANT USE SCHEMA, SELECT ON SCHEMA handbook.support TO `support-agents`;
