# Building AI Agents on Databricks (January 2027 edition)
# 17.6 Custom scorers and custom judges
# As printed in the book. See ERRATA.md for corrections.

from mlflow.entities import Feedback, SpanType, Trace
from mlflow.genai.scorers import scorer

@scorer
def cites_current_policy(*, trace: Trace) -> Feedback:
    sources = [
        doc["metadata"]["doc_uri"]
        for span in trace.search_spans(span_type=SpanType.RETRIEVER)
        for doc in (span.outputs or [])
    ]
    archived = [s for s in sources if s.startswith("policy_docs/archive/")]
    if archived:
        return Feedback(value=False, rationale=f"Retrieved archived documents: {archived}")
    return Feedback(value=True, rationale=f"{len(sources)} current documents retrieved")
