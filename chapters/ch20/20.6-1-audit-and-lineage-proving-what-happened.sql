-- Building AI Agents on Databricks (January 2027 edition)
-- 20.6 Audit and lineage: proving what happened
-- As printed in the book. See ERRATA.md for corrections.

-- Everything done on behalf of users by the support agent in the last week
SELECT event_time,
       service_name,
       action_name,
       identity_metadata.run_by AS caller,
       identity_metadata.run_as AS acting_as
FROM system.access.audit
WHERE event_date >= current_date() - INTERVAL 7 DAYS
  AND identity_metadata.run_by = '<agent service principal application ID>'
ORDER BY event_time DESC;
