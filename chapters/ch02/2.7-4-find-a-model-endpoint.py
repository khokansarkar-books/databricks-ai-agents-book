# Building AI Agents on Databricks (January 2027 edition)
# 2.7 Hands-on: set up the book's workspace — Step 4 — Find a model endpoint
# As printed in the book. See ERRATA.md for corrections.

from databricks.sdk import WorkspaceClient

w = WorkspaceClient()
for ep in w.serving_endpoints.list():
    print(ep.name)
