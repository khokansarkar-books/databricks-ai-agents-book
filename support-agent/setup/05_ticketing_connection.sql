-- Chapter 12, 12.2: HTTP connection to the ticketing system.
-- Replace the host with your ticketing system and store its token first:
--   databricks secrets put-secret handbook ticketing_token
CREATE CONNECTION ticketing_api TYPE HTTP
OPTIONS (
  host 'https://helpdesk.example.com',
  port '443',
  base_path '/api/v2',
  bearer_token secret('handbook', 'ticketing_token')
);

GRANT USE CONNECTION ON CONNECTION ticketing_api TO `support-agent-sp`;
