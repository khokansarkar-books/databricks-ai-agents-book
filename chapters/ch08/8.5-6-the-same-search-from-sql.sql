-- Building AI Agents on Databricks (January 2027 edition)
-- 8.5 Hands-on: index policy_chunks and query it — Step 5 — The same search from SQL
-- As printed in the book. See ERRATA.md for corrections.

SELECT chunk_id, chunk_to_retrieve, source_uri
FROM vector_search(
  index => 'handbook.support.policy_index',
  query_text => 'Can I return an opened item?',
  num_results => 5
);
