-- Building AI Agents on Databricks (January 2027 edition)
-- 21.4 Alerts that lead to traces
-- As printed in the book. See ERRATA.md for corrections.

-- Alert: a live judge's pass rate fell below its floor yesterday
WITH judged AS (
  SELECT scorer, app_version, trace_id, passed
  FROM support.ops.trace_feedback_daily
  WHERE day = current_date() - INTERVAL 1 DAY
    AND source IN ('LLM_JUDGE', 'CODE')
    AND scorer IN ('live_support_policy', 'live_cites_current_policy', 'live_safety')
)
SELECT scorer,
       app_version,
       COUNT(*) AS traces,
       AVG(CASE WHEN passed THEN 1.0 ELSE 0.0 END) AS pass_rate,
       slice(collect_list(CASE WHEN NOT passed THEN trace_id END), 1, 5) AS example_failures
FROM judged
GROUP BY scorer, app_version
HAVING COUNT(*) >= 50
   AND AVG(CASE WHEN passed THEN 1.0 ELSE 0.0 END) < 0.98;
