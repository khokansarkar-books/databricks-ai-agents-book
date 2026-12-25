# Building AI Agents on Databricks (January 2027 edition)
# 19.2 What a release is
# As printed in the book. See ERRATA.md for corrections.

# agent_server/start.py — runs once when the server starts
import os
import mlflow

GIT_SHA = os.environ.get("GIT_SHA", "local-dev")[:8]
APP_VERSION = os.environ.get("APP_VERSION", "dev")

mlflow.set_active_model(name=f"support-supervisor-{GIT_SHA}")
