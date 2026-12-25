# support-agent: the Acme support agent

The customer-support agent from *Building AI Agents on Databricks*, as it stands at the end of Part IV (Chapter 12). It answers order and refund questions with Unity Catalog functions, policy questions through the Genie Agent from Chapter 4, and opens tickets only after a support lead approves.

```
support-agent/
├── agent.toml                  # stores, tracing and the policy_agent binding (5.4, 6.4, 15.7)
├── agent/
│   ├── agent.py                # build_graph(): LangGraph ReAct agent (5.5, 10.6, 12.5)
│   ├── prompts/system.md       # the system prompt, versioned like code (Ch 1, 6, 10)
│   └── tools/
│       ├── order_tools.py      # get_order_status, refund_eligibility as UC functions (10.6)
│       └── tickets.py          # get_ticket, open_ticket with approval (12.5)
├── setup/
│   ├── 01_namespace_and_orders.sql
│   ├── 02_returns.sql          # for the Support analytics Genie Agent (9.5)
│   ├── 03_support_tools.sql
│   ├── 04_register_refund_eligibility.py
│   ├── 05_ticketing_connection.sql
│   ├── refund_eligibility.py
│   └── policy_docs/            # three sample Acme policies (PDF)
├── tests/                      # unit tests, no workspace needed
└── pyproject.toml
```

## Steps

Section numbers point to the book.

1. **Data and tools.** In a SQL editor, run `setup/01_namespace_and_orders.sql` and `setup/02_returns.sql` (2.7, 9.5). Create the service principal `support-agent-sp`, then run `setup/03_support_tools.sql` (10.3, 10.7). Open this folder as a Git folder in the workspace and run `setup/04_register_refund_eligibility.py` as a notebook (10.4).
2. **Policy documents.** Upload the sample policies to the volume (4.5 Step 1):
   ```bash
   databricks fs cp setup/policy_docs/ dbfs:/Volumes/handbook/support/policy_docs/current/ --recursive
   ```
3. **The policy Genie Agent.** Create `support_policy_agent` over the volume, as in 4.5 Steps 2 to 6, and note its ID.
4. **Ticketing.** Store your ticketing token with `databricks secrets put-secret handbook ticketing_token` (create the `handbook` scope first, 3.6), then run `setup/05_ticketing_connection.sql` with your host (12.2).
5. **Project.** Scaffold with `agentbricks init --framework langgraph support-agent` (5.5 Step 2). Copy `agent.toml`, `agent/prompts/system.md` and `agent/tools/` into it, put the Genie Agent ID in `agent.toml`, and build the template's graph with `build_graph()` from `agent/agent.py`, passing the template's checkpointer so approvals can pause and resume (12.5 Step 5). Set `AGENT_MODEL` to your chat endpoint.
6. **Run and deploy.** `agentbricks dev`, then `agentbricks doctor .` and `agentbricks deploy` (5.5 Steps 3 and 6). Grant `support-agent-sp` the permissions in 6.4 Step 3.

### Try it

- "Where is order 4417?" → `get_order_status` returns shipped, due 18 November 2026.
- "I opened my headphones 12 days ago and changed my mind. Can I get a refund?" → `refund_eligibility` returns store credit.
- "Order 4417 arrived broken and I want someone to call me." → `open_ticket` pauses for approval; nothing is created until a reviewer approves.

## Tests

```bash
pip install pytest langgraph langchain-core requests
pytest
```

The tests cover the refund rule against the sample returns policy, the ticket argument checks, the idempotency key, and the approval pause, resume and decline. They need no workspace.

## Status

Not yet run in a Databricks workspace. Differences from the printed listings are listed in [`../ERRATA.md`](../ERRATA.md).
