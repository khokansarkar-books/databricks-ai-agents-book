# Building AI Agents on Databricks (January 2027 edition)
# 1.6 Hands-on: a first tool-calling agent — Step 1 — Install and connect
# As printed in the book. See ERRATA.md for corrections.

import json
import mlflow
from databricks.sdk import WorkspaceClient

mlflow.openai.autolog()  # record every model call as a trace (Chapter 16)
client = WorkspaceClient().serving_endpoints.get_open_ai_client()
MODEL = "<a chat endpoint that supports tool calling>"  # copy a name from the Serving page
