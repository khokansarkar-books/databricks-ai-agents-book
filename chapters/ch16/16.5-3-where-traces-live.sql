-- Building AI Agents on Databricks (January 2027 edition)
-- 16.5 Where traces live
-- As printed in the book. See ERRATA.md for corrections.

GRANT USE CATALOG ON CATALOG support TO `support-supervisor-sp`;
GRANT USE SCHEMA ON SCHEMA support.agent_traces TO `support-supervisor-sp`;
GRANT MODIFY, SELECT ON TABLE support.agent_traces.support_otel_spans TO `support-supervisor-sp`;
-- repeat for support_otel_logs, support_otel_metrics and support_otel_annotations
-- readers also need CAN USE on the SQL warehouse
