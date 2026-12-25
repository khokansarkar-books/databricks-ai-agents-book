"""The refund rule from Chapter 10, checked against the returns policy."""
import sys
from pathlib import Path

import pytest

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "setup"))
from refund_eligibility import refund_eligibility  # noqa: E402


@pytest.mark.parametrize("days, opened, reason, verdict", [
    (12, True, "changed_mind", "store_credit"),   # the example printed in 10.4
    (12, False, "changed_mind", "full_refund"),
    (31, False, "changed_mind", "not_eligible"),
    (30, False, "late", "full_refund"),            # day 30 is still within 30 days
    (90, True, "damaged", "full_refund"),          # faulty items: always refunded
    (90, True, "wrong_item", "full_refund"),
])
def test_verdicts(days, opened, reason, verdict):
    assert refund_eligibility(days, opened, reason).split(":")[0] == verdict
