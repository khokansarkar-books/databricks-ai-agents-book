# Building AI Agents on Databricks (January 2027 edition)
# 1.6 Hands-on: a first tool-calling agent — Step 1 — Install and connect
# As printed in the book. See ERRATA.md for corrections.

%pip install -U openai mlflow databricks-sdk
dbutils.library.restartPython()
