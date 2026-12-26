# Errata and notes

For *Building AI Agents on Databricks*, January 2027 edition. `chapters/` keeps every listing exactly as printed; corrections and additions are made in `support-agent/` and recorded here.

## Corrections to the printed listings

Both are corrected in the book files of 26 December 2026, and `chapters/` now matches them. They stay listed here for readers with earlier copies.

| Section | Issue | What to do |
| --- | --- | --- |
| 4.5 Step 1 | The commands copy `returns_policy.pdf`, `shipping_policy.pdf` and `warranty_terms.pdf`, but Chapter 7 (7.2 and 7.6 Step 2) expects `returns_policy_2026.pdf`, `shipping_policy_2026.pdf` and `warranty_terms_2026.pdf` in `policy_docs/current/`. | Use the 2026 file names, as in `support-agent/setup/policy_docs/`, so the register join in 7.6 Step 4 matches. |
| 17.6 | The custom judge uses `databricks-gpt-5-mini`, which Databricks retired on 11 December 2026. | Use a current endpoint, for example `databricks-gpt-6-1-terra`. |

## Where `support-agent/` differs from the listings

- **One project for Parts II to IV.** The book adds to the support agent chapter by chapter. `support-agent/` holds the result after Chapter 12: the order tool as a Unity Catalog function (10.3) instead of the Chapter 5 Python tool, refund eligibility (10.4), the Genie Agent binding (6.4) and the ticket tools (12.5). The supervisor, memory and evaluation code from Parts V to VII are in `chapters/` only.
- **System prompt.** The book shows the prompt lines each chapter adds; `agent/prompts/system.md` combines them, starting from the Chapter 1 instruction.
- **Ticket tools (12.5).** The `WorkspaceClient` is created on first use rather than at import, and the argument checks and idempotency key are small functions, so the module can be unit-tested without a workspace. Behaviour is unchanged.
- **Refund rule (10.4).** The function is in its own file, `setup/refund_eligibility.py`, so the unit tests and the registration notebook use the same code.
- **Model endpoint.** The template defines the model; `agent/agent.py` reads it from `AGENT_MODEL`.

## What is not included

- Sample data for the finance and invoice capstones (Chapters 23 and 24); their listings are in `chapters/`.
- A ticketing system. Point the `ticketing_api` connection at your own, or at a mock that accepts `GET /tickets/{id}` and `POST /tickets`.

## What has been tested

- `support-agent/tests`: 11 unit tests pass (refund rules, ticket argument checks, idempotency, and the approval pause, resume and decline with a LangGraph checkpointer).
- **Not yet run in a Databricks workspace.** Product names and commands follow the Databricks documentation as of December 2026.
