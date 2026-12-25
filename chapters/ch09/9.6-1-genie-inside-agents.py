# Building AI Agents on Databricks (January 2027 edition)
# 9.6 Genie inside agents
# As printed in the book. See ERRATA.md for corrections.

from databricks.sdk import WorkspaceClient

w = WorkspaceClient()
msg = w.genie.start_conversation_and_wait(
    space_id=GENIE_SPACE_ID,
    content="How many UK returns were there in November, by reason?",
)
for att in msg.attachments or []:
    if att.text:
        print(att.text.content)          # Genie's written answer
    if att.query:
        print(att.query.query)           # the SQL it ran
