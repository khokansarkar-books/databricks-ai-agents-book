# Building AI Agents on Databricks (January 2027 edition)
# 15.3 Managed long-term memory
# As printed in the book. See ERRATA.md for corrections.

from langchain_core.tools import tool

def make_memory_tools(memory_store, actor_id: str):
    @tool
    def search_memory(query: str) -> str:
        """Search long-term memory for facts this customer has shared before,
        such as contact preferences or language. Use before asking them again."""
        results = memory_store.search(actor_id=actor_id, query=query, limit=10)
        return "\n".join(str(r) for r in results) or "nothing remembered"

    @tool
    def save_memory(fact: str) -> str:
        """Save ONE short, lasting fact the customer stated about themselves,
        such as 'prefers email'. Never save order details, payment data or guesses."""
        ...   # create an entry for actor_id with the AgentKit SDK
        return "saved"

    return [search_memory, save_memory]
