-- Building AI Agents on Databricks (January 2027 edition)
-- 10.7 Hands-on: move the support agent's tools into Unity Catalog — Step 2 — Grant the agent's identity
-- As printed in the book. See ERRATA.md for corrections.

GRANT USE CATALOG ON CATALOG handbook TO `support-agent-sp`;
GRANT USE SCHEMA, EXECUTE ON SCHEMA handbook.support_tools TO `support-agent-sp`;
GRANT SELECT ON TABLE handbook.support.orders TO `support-agent-sp`;
