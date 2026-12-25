-- Building AI Agents on Databricks (January 2027 edition)
-- 24.7 Governance, monitoring and cost
-- As printed in the book. See ERRATA.md for corrections.

SELECT usage_date, SUM(usage_quantity) AS dbus
FROM system.billing.usage
WHERE billing_origin_product = 'AI_FUNCTIONS'
  AND usage_date >= current_date() - INTERVAL 30 DAYS
GROUP BY usage_date
ORDER BY usage_date;
