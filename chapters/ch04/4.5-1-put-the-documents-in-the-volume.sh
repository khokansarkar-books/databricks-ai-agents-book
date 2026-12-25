# Building AI Agents on Databricks (January 2027 edition)
# 4.5 Hands-on: the support policy agent — Step 1 — Put the documents in the volume
# As printed in the book. See ERRATA.md for corrections.

databricks fs cp returns_policy_2026.pdf dbfs:/Volumes/handbook/support/policy_docs/current/
databricks fs cp shipping_policy_2026.pdf dbfs:/Volumes/handbook/support/policy_docs/current/
databricks fs cp warranty_terms_2026.pdf dbfs:/Volumes/handbook/support/policy_docs/current/
