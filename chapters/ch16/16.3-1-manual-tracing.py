# Building AI Agents on Databricks (January 2027 edition)
# 16.3 Manual tracing
# As printed in the book. See ERRATA.md for corrections.

import mlflow
from mlflow.entities import Document, SpanType

@mlflow.trace(span_type=SpanType.RETRIEVER, name="search_policies")
def search_policies(question: str, k: int = 5) -> list[Document]:
    rows = run_policy_search(question, k)   # the AI Search query from Chapter 8
    span = mlflow.get_current_active_span()
    span.set_attributes({"index": POLICY_INDEX, "k": k})
    return [
        Document(
            id=row["chunk_id"],
            page_content=row["text"],
            metadata={"doc_uri": row["path"]},
        )
        for row in rows
    ]
