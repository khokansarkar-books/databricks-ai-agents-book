-- Building AI Agents on Databricks (January 2027 edition)
-- 23.6 Writes: propose, approve, apply
-- As printed in the book. See ERRATA.md for corrections.

MERGE INTO finance.planning.forecast AS f
USING (SELECT * FROM finance.planning.forecast_proposals WHERE status = 'APPROVED') AS p
ON  f.entity = p.entity AND f.cost_center = p.cost_center AND f.period = p.period
WHEN MATCHED AND f.amount = p.current_amount THEN
  UPDATE SET f.amount = p.proposed_amount, f.last_proposal_id = p.proposal_id;

-- then mark proposals APPLIED where last_proposal_id matches, and STALE for the rest
