-- Building AI Agents on Databricks (January 2027 edition)
-- 7.6 Hands-on: build the policy_chunks table — Step 5 — Check the chunks
-- As printed in the book. See ERRATA.md for corrections.

-- Chunks per document and average size
SELECT source_uri, count(*) AS chunks, round(avg(length(chunk_to_retrieve))) AS avg_chars
FROM handbook.support.policy_chunks
GROUP BY source_uri;

-- Suspiciously short chunks
SELECT chunk_id, chunk_to_retrieve
FROM handbook.support.policy_chunks
WHERE length(trim(chunk_to_retrieve)) < 40;
