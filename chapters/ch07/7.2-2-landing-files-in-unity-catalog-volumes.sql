-- Building AI Agents on Databricks (January 2027 edition)
-- 7.2 Landing files in Unity Catalog volumes
-- As printed in the book. See ERRATA.md for corrections.

CREATE TABLE IF NOT EXISTS handbook.support.policy_register (
  file_name       STRING COMMENT 'File name in the current/ folder',
  policy_name     STRING COMMENT 'Human name, e.g. Returns policy',
  owner           STRING COMMENT 'Team that approves changes',
  region          STRING COMMENT 'UK, US or ALL',
  effective_date  DATE   COMMENT 'Date the policy takes effect'
) COMMENT 'One row per citable policy document';
