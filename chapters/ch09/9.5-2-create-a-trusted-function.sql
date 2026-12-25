-- Building AI Agents on Databricks (January 2027 edition)
-- 9.5 Hands-on: the support analytics Genie Agent — Step 2 — Create a trusted function
-- As printed in the book. See ERRATA.md for corrections.

CREATE OR REPLACE FUNCTION handbook.support.returns_by_reason(start_date DATE, end_date DATE)
RETURNS TABLE (reason STRING, returns BIGINT, refunds DECIMAL(12,2))
COMMENT 'Number of returns and total refunds by reason between two dates, inclusive'
RETURN
  SELECT reason, count(*) AS returns, sum(refund_amount) AS refunds
  FROM handbook.support.returns
  WHERE returned_on BETWEEN start_date AND end_date
  GROUP BY reason;
