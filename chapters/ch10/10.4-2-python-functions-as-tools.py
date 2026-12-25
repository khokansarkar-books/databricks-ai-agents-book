# Building AI Agents on Databricks (January 2027 edition)
# 10.4 Python functions as tools
# As printed in the book. See ERRATA.md for corrections.

from unitycatalog.ai.core.databricks import DatabricksFunctionClient

client = DatabricksFunctionClient()

def refund_eligibility(days_since_delivery: int, item_opened: bool, reason: str) -> str:
    """
    Decide whether an Acme return qualifies for a refund under the 2026 returns policy.

    Args:
        days_since_delivery: Whole days between delivery and the return request.
        item_opened: True if the customer has opened the item.
        reason: One of damaged, wrong_item, changed_mind, late.

    Returns:
        A verdict (full_refund, store_credit or not_eligible) and the rule applied.
    """
    if reason in ("damaged", "wrong_item"):
        return "full_refund: faulty or wrong items are always refunded"
    if days_since_delivery > 30:
        return "not_eligible: more than 30 days since delivery"
    if item_opened:
        return "store_credit: opened items within 30 days get store credit"
    return "full_refund: unopened and within 30 days"

client.create_python_function(
    func=refund_eligibility, catalog="handbook", schema="support_tools", replace=True
)

client.execute_function(
    function_name="handbook.support_tools.refund_eligibility",
    parameters={"days_since_delivery": 12, "item_opened": True, "reason": "changed_mind"},
).value   # 'store_credit: opened items within 30 days get store credit'
