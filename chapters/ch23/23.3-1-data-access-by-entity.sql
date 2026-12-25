-- Building AI Agents on Databricks (January 2027 edition)
-- 23.3 Data access by entity
-- As printed in the book. See ERRATA.md for corrections.

CREATE OR REPLACE FUNCTION finance.security.entity_filter(entity STRING)
RETURN is_account_group_member('finance-global')
    OR is_account_group_member(concat('finance-', lower(entity)));

ALTER TABLE finance.gl.actuals         SET ROW FILTER finance.security.entity_filter ON (entity);
ALTER TABLE finance.planning.forecast  SET ROW FILTER finance.security.entity_filter ON (entity);
