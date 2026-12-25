-- Building AI Agents on Databricks (January 2027 edition)
-- 7.6 Hands-on: build the policy_chunks table — Step 3 — Parse once, keep the result
-- As printed in the book. See ERRATA.md for corrections.

CREATE OR REPLACE TABLE handbook.support.policy_parsed AS
SELECT path,
       ai_parse_document(content, map('version', '2.0')) AS parsed
FROM READ_FILES('/Volumes/handbook/support/policy_docs/current/', format => 'binaryFile');

-- Any file that failed to parse?
SELECT path, parsed:error_status
FROM handbook.support.policy_parsed
WHERE parsed:error_status IS NOT NULL;
