# Building AI Agents on Databricks (January 2027 edition)
# 17.7 Running and comparing evaluations
# As printed in the book. See ERRATA.md for corrections.

import uuid
from mlflow.genai.scorers import (
    Correctness, RelevanceToQuery, RetrievalGroundedness,
    RetrievalRelevance, RetrievalSufficiency, Safety, ToolCallEfficiency,
)

def predict(question: str) -> str:
    return handle(
        question,
        session_id=f"eval-{uuid.uuid4()}",
        customer_id="cust-eval",
        channel="eval",
    )

scorers = [
    Correctness(), RelevanceToQuery(), Safety(),
    RetrievalGroundedness(), RetrievalRelevance(), RetrievalSufficiency(),
    ToolCallEfficiency(),
    support_rules, per_record_rules,
    cites_current_policy, escalation_judge,
]

results = mlflow.genai.evaluate(
    data=mlflow.genai.datasets.get_dataset("support.eval.support_eval"),
    predict_fn=predict,
    scorers=scorers,
)
for name, value in results.metrics.items():
    print(name, value)
