# Building AI Agents on Databricks (January 2027 edition)
# 12.5 Hands-on: read and open tickets with approval — Step 3 — The read tool
# As printed in the book. See ERRATA.md for corrections.

from langchain_core.tools import tool

@tool
def get_ticket(ticket_id: str) -> str:
    """Read the status and latest update of ONE existing support ticket by its ID, e.g. T-2041."""
    t = call_ticketing("GET", f"/tickets/{ticket_id}")
    return f"{t['id']}: {t['status']}, last update: {t['last_update']}"
