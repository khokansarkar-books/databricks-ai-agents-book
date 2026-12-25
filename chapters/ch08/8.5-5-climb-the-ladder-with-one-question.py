# Building AI Agents on Databricks (January 2027 edition)
# 8.5 Hands-on: index policy_chunks and query it — Step 4 — Climb the ladder with one question
# As printed in the book. See ERRATA.md for corrections.

Q = "I'm in the UK. Can I return headphones I've opened?"
COLS = ["chunk_id", "chunk_to_retrieve", "source_uri", "pages", "region"]

baseline = index.similarity_search(query_text=Q, columns=COLS, num_results=5)

hybrid = index.similarity_search(query_text=Q, columns=COLS, num_results=5,
                                 query_type="HYBRID")

filtered = index.similarity_search(query_text=Q, columns=COLS, num_results=5,
                                   query_type="HYBRID",
                                   filters={"region": ["UK", "ALL"]})

reranked = index.similarity_search(
    query_text=Q, columns=COLS, num_results=5,
    query_type="HYBRID",
    filters={"region": ["UK", "ALL"]},
    reranker={"model": "databricks_reranker",
              "parameters": {"columns_to_rerank": ["chunk_to_retrieve"]}},
)
