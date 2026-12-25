-- Building AI Agents on Databricks (January 2027 edition)
-- 24.3 The pipeline
-- As printed in the book. See ERRATA.md for corrections.

CREATE OR REFRESH STREAMING TABLE ap.invoices.parsed AS
SELECT
  path,
  modificationTime AS received_at,
  ai_parse_document(content, map('version', '2.0')) AS parsed
FROM STREAM read_files('/Volumes/ap/inbox/invoices/', format => 'binaryFile');
