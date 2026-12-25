-- Building AI Agents on Databricks (January 2027 edition)
-- 7.6 Hands-on: build the policy_chunks table — Step 4 — Chunk, enrich and flatten
-- As printed in the book. See ERRATA.md for corrections.

CREATE OR REPLACE TABLE handbook.support.policy_chunks
TBLPROPERTIES (delta.enableChangeDataFeed = true) AS
WITH prepped AS (
  SELECT path,
         ai_prep_search(parsed, map('schema', '["policy_name", "region"]')) AS result
  FROM handbook.support.policy_parsed
),
chunks AS (
  SELECT
    p.path,
    chunk.value:chunk_id::STRING          AS chunk_id,
    chunk.value:chunk_position::INT       AS chunk_position,
    chunk.value:chunk_to_retrieve::STRING AS chunk_to_retrieve,
    chunk.value:chunk_to_embed::STRING    AS chunk_to_embed,
    to_json(chunk.value:pages)            AS pages   -- plain text, so the index can sync it
  FROM prepped p,
       LATERAL variant_explode(p.result:document.contents) AS chunk
)
SELECT c.chunk_id, c.chunk_position, c.chunk_to_retrieve, c.chunk_to_embed, c.pages,
       r.policy_name, r.region, r.effective_date,
       c.path AS source_uri
FROM chunks c
JOIN handbook.support.policy_register r
  ON element_at(split(c.path, '/'), -1) = r.file_name;
