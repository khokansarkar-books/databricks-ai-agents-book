-- Building AI Agents on Databricks (January 2027 edition)
-- 12.2 Unity Catalog HTTP connections
-- As printed in the book. See ERRATA.md for corrections.

CREATE CONNECTION ticketing_api TYPE HTTP
OPTIONS (
  host 'https://helpdesk.example.com',
  port '443',
  base_path '/api/v2',
  bearer_token secret('handbook', 'ticketing_token')
);

GRANT USE CONNECTION ON CONNECTION ticketing_api TO `support-agent-sp`;
