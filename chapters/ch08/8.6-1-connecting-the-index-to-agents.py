# Building AI Agents on Databricks (January 2027 edition)
# 8.6 Connecting the index to agents
# As printed in the book. See ERRATA.md for corrections.

from databricks_langchain import VectorSearchRetrieverTool

policy_search = VectorSearchRetrieverTool(
    index_name="handbook.support.policy_index",
    num_results=5,
    columns=["chunk_to_retrieve", "source_uri", "pages"],
    query_type="HYBRID",
    tool_name="search_policies",
    tool_description="Search Acme's returns, shipping and warranty policies. "
                     "Use for policy questions; never for order status.",
)
