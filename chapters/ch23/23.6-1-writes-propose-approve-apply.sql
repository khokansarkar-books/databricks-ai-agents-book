-- Building AI Agents on Databricks (January 2027 edition)
-- 23.6 Writes: propose, approve, apply
-- As printed in the book. See ERRATA.md for corrections.

CREATE TABLE finance.planning.forecast_proposals (
  proposal_id      STRING,
  requested_by     STRING,          -- from the authenticated session, never from the model
  requested_at     TIMESTAMP,
  entity           STRING,
  cost_center      STRING,
  period           DATE,
  current_amount   DECIMAL(18,2),
  proposed_amount  DECIMAL(18,2),
  reason           STRING,
  trace_id         STRING,
  status           STRING,          -- PENDING, APPROVED, REJECTED, APPLIED, STALE
  decided_by       STRING,
  decided_at       TIMESTAMP,
  decision_note    STRING
);

GRANT SELECT ON TABLE finance.planning.forecast_proposals TO `finance-analysts`;
GRANT SELECT, MODIFY ON TABLE finance.planning.forecast_proposals TO `finance-analyst-agent-sp`;
