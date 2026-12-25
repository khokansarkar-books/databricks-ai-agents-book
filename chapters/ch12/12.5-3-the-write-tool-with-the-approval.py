# Building AI Agents on Databricks (January 2027 edition)
# 12.5 Hands-on: read and open tickets with approval — Step 4 — The write tool, with the approval gate inside it
# As printed in the book. See ERRATA.md for corrections.

import hashlib
from langgraph.types import interrupt

ALLOWED_PRIORITY = {"low", "normal", "high"}

@tool
def open_ticket(order_id: str, summary: str, priority: str = "normal") -> str:
    """Open a support ticket for ONE order. A support lead must approve it before it is created.
    priority: low, normal or high. Use only when the customer's problem needs a person."""
    if priority not in ALLOWED_PRIORITY:
        return "rejected: priority must be low, normal or high"
    if len(summary) > 500:
        return "rejected: summary must be 500 characters or fewer"

    decision = interrupt({          # pauses the run until a reviewer answers
        "action": "open_ticket",
        "order_id": order_id,
        "summary": summary,
        "priority": priority,
    })
    if decision.get("approved") is not True:
        return f"not created: {decision.get('reason', 'declined by the reviewer')}"

    key = hashlib.sha256(f"{order_id}|{summary}".encode()).hexdigest()
    t = call_ticketing("POST", "/tickets",
                       json={"order_id": order_id, "summary": summary, "priority": priority},
                       extra_headers={"Idempotency-Key": key})
    return f"created {t['id']} with priority {priority}"
