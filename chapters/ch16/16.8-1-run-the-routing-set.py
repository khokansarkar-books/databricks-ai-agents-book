# Building AI Agents on Databricks (January 2027 edition)
# 16.8 Hands-on: trace the support supervisor and find the bad answer — Step 4 — Run the routing set
# As printed in the book. See ERRATA.md for corrections.

for i, q in enumerate(ROUTING_QUESTIONS):
    handle(q, session_id=f"lab16-{i}", customer_id="cust-test-01", channel="lab")
