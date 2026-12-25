-- Building AI Agents on Databricks (January 2027 edition)
-- 2.7 Hands-on: set up the book's workspace — Step 1 — Create the namespace
-- As printed in the book. See ERRATA.md for corrections.

CREATE CATALOG IF NOT EXISTS handbook;
CREATE SCHEMA IF NOT EXISTS handbook.support
  COMMENT 'Customer-support agent from the handbook';
CREATE VOLUME IF NOT EXISTS handbook.support.policy_docs;
