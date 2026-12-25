-- Building AI Agents on Databricks (January 2027 edition)
-- 24.3 The pipeline
-- As printed in the book. See ERRATA.md for corrections.

CREATE OR REFRESH STREAMING TABLE ap.invoices.classified AS
SELECT
  path, received_at, parsed,
  ai_classify(
    parsed,
    '["invoice", "credit_note", "statement", "payment_reminder", "other"]',
    map('version', '2.1')
  ):response[0]:value::string AS doc_type
FROM STREAM ap.invoices.parsed
WHERE try_cast(parsed:error_status AS STRING) IS NULL;
