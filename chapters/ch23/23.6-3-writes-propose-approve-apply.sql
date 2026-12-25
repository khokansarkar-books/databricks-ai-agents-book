-- Building AI Agents on Databricks (January 2027 edition)
-- 23.6 Writes: propose, approve, apply
-- As printed in the book. See ERRATA.md for corrections.

UPDATE finance.planning.forecast_proposals
SET status = :decision, decided_by = :approver, decided_at = current_timestamp(),
    decision_note = :note
WHERE proposal_id = :proposal_id
  AND status = 'PENDING'
  AND requested_by <> :approver;
