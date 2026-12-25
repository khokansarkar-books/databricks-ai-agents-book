# Building AI Agents on Databricks (January 2027 edition)
# 17.5 Guidelines judges
# As printed in the book. See ERRATA.md for corrections.

from mlflow.genai.scorers import Guidelines, ExpectationsGuidelines

support_rules = Guidelines(
    name="support_policy",
    guidelines=[
        "The response must not promise refunds, credits or exceptions to policy.",
        "If the agent cannot resolve the request, it must offer to open a ticket.",
        "The response must not mention tools, specialists, indexes or other internal systems.",
    ],
)
per_record_rules = ExpectationsGuidelines()
