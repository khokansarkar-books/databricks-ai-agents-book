# Building AI Agents on Databricks (January 2027 edition)
# 16.2 Automatic tracing
# As printed in the book. See ERRATA.md for corrections.

import mlflow

mlflow.langchain.autolog()   # LangGraph graph steps, model calls and tools
mlflow.openai.autolog()      # any direct Foundation Model API calls

mlflow.set_tracking_uri("databricks")
mlflow.set_experiment("/Shared/support-supervisor-dev")

result = supervisor.invoke(
    {"messages": [("user", "Can I return a jacket I bought five weeks ago?")]}
)
