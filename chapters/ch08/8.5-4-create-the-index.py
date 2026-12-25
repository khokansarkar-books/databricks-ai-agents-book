# Building AI Agents on Databricks (January 2027 edition)
# 8.5 Hands-on: index policy_chunks and query it — Step 3 — Create the index
# As printed in the book. See ERRATA.md for corrections.

index = client.create_delta_sync_index_and_wait(
    endpoint_name="handbook-search",
    index_name="handbook.support.policy_index",
    source_table_name="handbook.support.policy_chunks",
    primary_key="chunk_id",
    pipeline_type="TRIGGERED",
    embedding_source_column="chunk_to_embed",
    embedding_model_endpoint_name="databricks-qwen3-embedding-0-6b",
    columns_to_sync=["chunk_to_retrieve", "source_uri", "pages",
                     "policy_name", "region", "effective_date"],
)
