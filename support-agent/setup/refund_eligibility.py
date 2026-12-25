"""The refund rule from Chapter 10 (10.4), kept in its own file so it can be unit-tested
and registered as a Unity Catalog Python function by 04_register_refund_eligibility.py."""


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
