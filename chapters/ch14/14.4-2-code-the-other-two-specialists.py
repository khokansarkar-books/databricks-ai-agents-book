# Building AI Agents on Databricks (January 2027 edition)
# 14.4 Build B: a coded supervisor in LangGraph — Step 2 — Code the other two specialists
# As printed in the book. See ERRATA.md for corrections.

import json, os, uuid, requests
from databricks.sdk import WorkspaceClient
from langchain_core.tools import tool

w = WorkspaceClient()

def result(status: str, answer: str, sources: list[str] | None = None) -> str:
    return json.dumps({"status": status, "answer": answer, "sources": sources or []})

@tool
def ask_analytics(question: str) -> str:
    """<Analytics description from 14.3>"""
    msg = w.genie.start_conversation_and_wait(space_id=os.environ["GENIE_SPACE_ID"],
                                              content=question)
    texts = [a.text.content for a in (msg.attachments or []) if a.text]
    sqls = [a.query.query for a in (msg.attachments or []) if a.query]
    if not texts and not sqls:
        return result("needs_info", "The analytics agent could not answer; ask for a date range.")
    return result("answered", "\n".join(texts), sqls)

@tool
def ask_actions(request: str) -> str:
    """<Actions description from 14.3>"""
    body = {"id": str(uuid.uuid4()), "session_id": str(uuid.uuid4()),
            "input": [{"role": "user", "content": request}]}
    r = requests.post(f"{os.environ['ACTIONS_AGENT_URL']}/api/invocations",
                      headers={**w.config.authenticate(), "Content-Type": "application/json"},
                      json=body, timeout=60)
    r.raise_for_status()
    return result("answered", r.text)  # parse the agent's reply format here
