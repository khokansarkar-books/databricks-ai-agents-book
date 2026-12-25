"""Ticket tools from Chapter 12: argument checks, idempotency and the approval pause."""
from typing import TypedDict

from langgraph.checkpoint.memory import MemorySaver
from langgraph.graph import END, START, StateGraph
from langgraph.types import Command

from agent.tools import tickets


def test_rejects_unknown_priority_before_asking_a_reviewer():
    out = tickets.open_ticket.invoke({"order_id": "4417", "summary": "Broken", "priority": "urgent"})
    assert out == "rejected: priority must be low, normal or high"


def test_rejects_long_summary():
    assert tickets.check_ticket_request("x" * 501, "normal").startswith("rejected")
    assert tickets.check_ticket_request("x" * 500, "normal") is None


def test_idempotency_key_is_stable():
    a = tickets.idempotency_key("4417", "Arrived broken")
    assert a == tickets.idempotency_key("4417", "Arrived broken")
    assert a != tickets.idempotency_key("4418", "Arrived broken")


class State(TypedDict):
    out: str


def _graph():
    def node(state: State):
        return {"out": tickets.open_ticket.func("4417", "Arrived broken, customer wants a call", "high")}
    g = StateGraph(State)
    g.add_node("open", node)
    g.add_edge(START, "open")
    g.add_edge("open", END)
    return g.compile(checkpointer=MemorySaver())


def test_ticket_waits_for_approval_then_is_created_once(monkeypatch):
    calls = []

    def fake_call(method, path, json=None, extra_headers=None):
        calls.append((method, path, json, extra_headers))
        return {"id": "T-2291"}

    monkeypatch.setattr(tickets, "call_ticketing", fake_call)
    app, cfg = _graph(), {"configurable": {"thread_id": "t1"}}

    first = app.invoke({"out": ""}, cfg)
    assert "__interrupt__" in first and not calls          # paused, nothing created yet
    assert first["__interrupt__"][0].value["priority"] == "high"

    done = app.invoke(Command(resume={"approved": True}), cfg)
    assert done["out"] == "created T-2291 with priority high"
    assert len(calls) == 1 and calls[0][1] == "/tickets"
    assert "Idempotency-Key" in calls[0][3]


def test_declined_ticket_is_not_created(monkeypatch):
    monkeypatch.setattr(tickets, "call_ticketing", lambda *a, **k: (_ for _ in ()).throw(AssertionError))
    app, cfg = _graph(), {"configurable": {"thread_id": "t2"}}
    app.invoke({"out": ""}, cfg)
    done = app.invoke(Command(resume={"approved": False, "reason": "duplicate of T-2290"}), cfg)
    assert done["out"] == "not created: duplicate of T-2290"
