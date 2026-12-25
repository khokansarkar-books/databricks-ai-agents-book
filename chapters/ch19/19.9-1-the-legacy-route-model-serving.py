# Building AI Agents on Databricks (January 2027 edition)
# 19.9 The legacy route: Model Serving
# As printed in the book. See ERRATA.md for corrections.

import mlflow
from databricks import agents

mlflow.set_registry_uri("databricks-uc")
with mlflow.start_run():
    info = mlflow.pyfunc.log_model(
        name="agent",
        python_model="agent.py",
        resources=RESOURCES,            # endpoints, indexes, functions, Genie Agents
        registered_model_name="support.agents.support_supervisor",
    )
agents.deploy("support.agents.support_supervisor", info.registered_model_version)
