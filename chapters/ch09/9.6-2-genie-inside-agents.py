# Building AI Agents on Databricks (January 2027 edition)
# 9.6 Genie inside agents
# As printed in the book. See ERRATA.md for corrections.

@tool
def ask_support_analytics(question: str) -> str:
    """Answer questions about many orders or returns at once: counts, totals, trends,
    rankings by region or reason. Never use this for one specific order or for policy."""
    ...
