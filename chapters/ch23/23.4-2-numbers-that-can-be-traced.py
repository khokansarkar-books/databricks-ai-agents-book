# Building AI Agents on Databricks (January 2027 edition)
# 23.4 Numbers that can be traced
# As printed in the book. See ERRATA.md for corrections.

import re
from mlflow.entities import Feedback, Trace
from mlflow.genai.scorers import scorer

AMOUNT = re.compile(r"-?\d{1,3}(?:,\d{3})+(?:\.\d+)?|-?\d+\.\d+|-?\d{4,}")

def _amounts(text: str) -> set[float]:
    found = set()
    for token in AMOUNT.findall(text or ""):
        value = float(token.replace(",", ""))
        if not (1900 <= value <= 2100 and "." not in token and "," not in token):  # skip years
            found.add(round(value, 2))
    return found

@scorer
def numbers_match_query(*, outputs, trace: Trace) -> Feedback:
    supported = set()
    for span in trace.search_spans(name="ask_genie"):
        for row in (span.outputs or {}).get("rows", []):
            for cell in row:
                try:
                    supported.add(round(float(str(cell).replace(",", "")), 2))
                except ValueError:
                    pass
    unsupported = sorted(_amounts(str(outputs)) - supported)
    if unsupported:
        return Feedback(value=False, rationale=f"Amounts not found in any query result: {unsupported}")
    return Feedback(value=True, rationale="Every amount in the answer appears in a query result.")
