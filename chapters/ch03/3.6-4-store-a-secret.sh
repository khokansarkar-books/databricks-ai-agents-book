# Building AI Agents on Databricks (January 2027 edition)
# 3.6 Hands-on: from laptop to workspace — Step 3 — Store a secret
# As printed in the book. See ERRATA.md for corrections.

databricks secrets create-scope handbook
databricks secrets put-secret handbook ticketing_token   # prompts for the value
