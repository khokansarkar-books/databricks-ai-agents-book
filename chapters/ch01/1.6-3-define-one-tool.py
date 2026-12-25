# Building AI Agents on Databricks (January 2027 edition)
# 1.6 Hands-on: a first tool-calling agent — Step 2 — Define one tool
# As printed in the book. See ERRATA.md for corrections.

ORDERS = {"4417": {"status": "shipped", "eta": "2026-11-18"}}

def get_order_status(order_id: str) -> dict:
    return ORDERS.get(order_id, {"status": "not_found"})

TOOLS = [{
    "type": "function",
    "function": {
        "name": "get_order_status",
        "description": "Look up the shipping status and ETA of one Acme order by its order ID.",
        "parameters": {
            "type": "object",
            "properties": {"order_id": {"type": "string", "description": "Order number, digits only"}},
            "required": ["order_id"],
        },
    },
}]
