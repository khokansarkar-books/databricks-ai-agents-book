# Databricks notebook source
# Chapter 10, 10.4: register refund_eligibility as a Unity Catalog Python function.
# Run in a notebook from this folder (a Git folder in the workspace).

# COMMAND ----------
# MAGIC %pip install unitycatalog-ai[databricks]
# MAGIC dbutils.library.restartPython()

# COMMAND ----------
from unitycatalog.ai.core.databricks import DatabricksFunctionClient
from refund_eligibility import refund_eligibility

client = DatabricksFunctionClient()
client.create_python_function(
    func=refund_eligibility, catalog="handbook", schema="support_tools", replace=True
)

# COMMAND ----------
client.execute_function(
    function_name="handbook.support_tools.refund_eligibility",
    parameters={"days_since_delivery": 12, "item_opened": True, "reason": "changed_mind"},
).value   # 'store_credit: opened items within 30 days get store credit'
