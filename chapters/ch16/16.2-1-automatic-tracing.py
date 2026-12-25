# Building AI Agents on Databricks (January 2027 edition)
# 16.2 Automatic tracing
# As printed in the book. See ERRATA.md for corrections.

%pip install --upgrade "mlflow[databricks]>=3.1.0" langgraph databricks-langchain
dbutils.library.restartPython()
