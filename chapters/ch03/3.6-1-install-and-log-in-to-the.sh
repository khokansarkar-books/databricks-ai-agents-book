# Building AI Agents on Databricks (January 2027 edition)
# 3.6 Hands-on: from laptop to workspace — Step 1 — Install and log in to the Databricks CLI
# As printed in the book. See ERRATA.md for corrections.

# macOS: brew tap databricks/tap && brew install databricks
# other systems: see the CLI install page
databricks -v
databricks auth login --host https://<your-workspace-url>
