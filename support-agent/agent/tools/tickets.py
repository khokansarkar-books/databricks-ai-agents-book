"""Ticket tools through the Unity Catalog HTTP connection (Chapter 12, 12.5 Steps 2 to 4).

Difference from the printed listings: the WorkspaceClient is created on first use instead of
at import, so the module can be imported (and unit-tested) without a workspace. See ERRATA.md.
"""
import hashlib
from functools import lru_cache

import requests
from langchain_core.tools import tool
from langgraph.types import interrupt

ALLOWED_PRIORITY = {"low", "normal", "high"}


@lru_cache(maxsize=1)
def _client():
    from databricks.sdk import WorkspaceClient
    return WorkspaceClient()


def call_ticketing(method: str, path: str, json: dict | None = None,
                   extra_headers: dict | None = None) -> dict:
    w = _client()
    proxy = f"{w.config.host}/api/2.0/unity-catalog/connections/ticketing_api/proxy"
    headers = {**w.config.authenticate(), "Content-Type": "application/json",
               **(extra_headers or {})}
    resp = requests.request(method, f"{proxy}{path}", headers=headers, json=json, timeout=10)
    resp.raise_for_status()
    return resp.json()


@tool
def get_ticket(ticket_id: str) -> str:
    """Read the status and latest update of ONE existing support ticket by its ID, e.g. T-2041."""
    t = call_ticketing("GET", f"/tickets/{ticket_id}")
    return f"{t['id']}: {t['status']}, last update: {t['last_update']}"


def check_ticket_request(summary: str, priority: str) -> str | None:
    """Argument checks that run before any reviewer is asked. Returns a rejection or None."""
    if priority not in ALLOWED_PRIORITY:
        return "rejected: priority must be low, normal or high"
    if len(summary) > 500:
        return "rejected: summary must be 500 characters or fewer"
    return None


def idempotency_key(order_id: str, summary: str) -> str:
    return hashlib.sha256(f"{order_id}|{summary}".encode()).hexdigest()


@tool
def open_ticket(order_id: str, summary: str, priority: str = "normal") -> str:
    """Open a support ticket for ONE order. A support lead must approve it before it is created.
    priority: low, normal or high. Use only when the customer's problem needs a person."""
    rejection = check_ticket_request(summary, priority)
    if rejection:
        return rejection

    decision = interrupt({          # pauses the run until a reviewer answers
        "action": "open_ticket",
        "order_id": order_id,
        "summary": summary,
        "priority": priority,
    })
    if decision.get("approved") is not True:
        return f"not created: {decision.get('reason', 'declined by the reviewer')}"

    t = call_ticketing("POST", "/tickets",
                       json={"order_id": order_id, "summary": summary, "priority": priority},
                       extra_headers={"Idempotency-Key": idempotency_key(order_id, summary)})
    return f"created {t['id']} with priority {priority}"
