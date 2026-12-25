# Building AI Agents on Databricks (January 2027 edition)
# 3.6 Hands-on: from laptop to workspace — Step 4 — Create, validate and deploy the bundle
# As printed in the book. See ERRATA.md for corrections.

databricks bundle init            # choose the default Python template, name it support-agent
cd support-agent
# replace databricks.yml and resources/ with the files from 3.5
databricks bundle validate
databricks bundle deploy -t dev
databricks bundle run -t dev smoke_test
