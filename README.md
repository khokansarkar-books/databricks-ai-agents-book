<p align="center">
  <a href="https://www.amazon.com/dp/B0HRSRTC3T"><img src="docs/images/cover.jpg" width="240" alt="Building AI Agents on Databricks book cover"></a>
</p>

<h1 align="center">Building AI Agents on Databricks</h1>
<p align="center"><b>From a first prompt to governed, evaluated multi-agent systems in production</b><br>
Companion code for the book by Khokan Sarkar · January 2027 edition<br>
The Databricks Data and AI Engineering Series</p>

<p align="center">
  <a href="https://www.amazon.com/dp/B0HRSRTC3T">Kindle</a> ·
  <a href="https://www.amazon.com/dp/B0HRV5CD34">Paperback</a>
</p>

## About the book

An AI agent that works in a demo is easy to build. An agent that answers from your company's data, takes actions safely and can prove it is getting better is not. The book follows one customer-support agent for the fictional retailer Acme across 24 chapters: from a first tool-calling loop, through Genie Agents, code-first agents with the Agent Bricks CLI, retrieval, Unity Catalog tools, MCP and human approval, to supervisors, memory, MLflow 3 tracing, evaluation, deployment, governance and monitoring. Three capstones repeat the method for support, finance and document extraction.

## What you will build

- A first tool-calling agent in a notebook (Chapter 1)
- A no-code **Genie Agent** that answers policy questions from documents in a Unity Catalog volume (Chapter 4)
- A **LangGraph** support agent built and deployed with the **Agent Bricks CLI** (Chapter 5), with the Genie Agent bound as a tool (Chapter 6)
- Retrieval with **AI Search**, and Genie text-to-SQL over governed tables (Chapters 7 to 9)
- Tools as **Unity Catalog functions**, **MCP servers** and an HTTP connection to a ticketing system, with **human approval** before any ticket is opened (Chapters 10 to 12)
- A supervisor with three specialists, memory and background runs (Chapters 13 to 15)
- **MLflow 3** traces, evaluation datasets, judges and expert feedback (Chapters 16 to 18)
- A release pipeline with an evaluation gate, guardrails and live monitoring (Chapters 19 to 21)

<p align="center"><img src="docs/images/figure-1.2-agent-anatomy.png" width="720" alt="Figure 1.2: agent anatomy"><br>
<i>Figure 1.2. The model reasons; instructions, memory, tools and knowledge decide what it knows and can do.</i></p>

<p align="center"><img src="docs/images/figure-6.2-one-agent-two-tools.png" width="720" alt="Figure 6.2: one agent, two tools"><br>
<i>Figure 6.2. The support agent in this repository: one question, two tools.</i></p>

<p align="center"><img src="docs/images/figure-22.1-capstone-architecture.png" width="720" alt="Figure 22.1: capstone architecture"><br>
<i>Figure 22.1. The finished customer-support system from Capstone A.</i></p>

<p align="center"><b>Get the book:</b>
  <a href="https://www.amazon.com/dp/B0HRSRTC3T">Kindle</a> ·
  <a href="https://www.amazon.com/dp/B0HRV5CD34">Paperback</a></p>

## What is here

| Folder | What it holds |
| --- | --- |
| [`chapters/`](chapters/) | All 133 listings from the book, exactly as printed, one file each, named by section number (for example `5.5-5-add-the-order-tool.py`), with an [index](chapters/README.md) |
| [`support-agent/`](support-agent/) | The Acme support agent from Parts II to IV as one Agent Bricks CLI project: `agent.toml` with the Genie Agent binding, the LangGraph agent, Unity Catalog tools, ticket tools with approval, setup SQL, sample policy documents and unit tests |
| [`ERRATA.md`](ERRATA.md) | Corrections to the printed listings, where `support-agent/` differs from them, and what has been tested |

## Requirements

- A Databricks workspace with Unity Catalog, a serverless or pro SQL warehouse, and permission to create a catalog
- A chat model endpoint (Foundation Model APIs or an external model through Unity Gateway)
- The Databricks CLI and the Agent Bricks CLI (`uv tool install databricks-agentbricks`), Python 3.11 or later
- For Chapter 12: a ticketing system with an HTTP API, or a mock of one

Several features the book uses are in Beta or Public Preview (the Agent Bricks CLI, Genie Agents with volumes, Agent mode). Check the sources at the end of each chapter for their current state.

## Run the support agent

The steps are in [`support-agent/README.md`](support-agent/README.md). In short: run the setup SQL, upload the sample policies to the volume, create the Genie Agent (Chapter 4), scaffold a project with `agentbricks init`, copy in the files from `support-agent/`, then `agentbricks dev` and `agentbricks deploy`.

**Tested so far:** the unit tests in `support-agent/tests` pass (refund rules, ticket checks, and the approval pause and resume). **Not yet run in a Databricks workspace.** If a step fails for you, please open an issue with the section number and the error message.

## Clean up

```sql
DROP CATALOG IF EXISTS handbook CASCADE;
DROP CONNECTION IF EXISTS ticketing_api;
```

Then delete the Genie Agents, the deployed app (`databricks apps delete agent-bricks-support-agent`) and the MLflow experiment.

## Enjoying the book?

If this book or its code helped you, please consider leaving a short, honest review on Amazon. Reviews help other engineers find the book and help keep the series up to date.

**[Write a review on Amazon](https://www.amazon.com/review/create-review?asin=B0HRSRTC3T)** · ⭐ Star this repository on GitHub

## On the website

- [Posts from this book](https://khokansarkar-books.github.io/books/databricks-ai-agents/#posts): short, practical fixes for real problems

## Also in The Databricks Data and AI Engineering Series

- [Databricks for Data Engineers](https://www.amazon.com/dp/B0HRVF55LK)
- [Mastering Databricks Lakeflow](https://www.amazon.com/dp/B0GZ46MK6C)
- [Mastering Databricks Unity Catalog](https://www.amazon.com/dp/B0HQQ1GY8Z)
- [Mastering Databricks Lakebase](https://www.amazon.com/dp/B0HV24RDYT)
- [The Data Architect's Guide to Databricks](https://www.amazon.com/dp/B0HCPJPNCR)
- [Databricks AI/BI and Advanced Analytics](https://www.amazon.com/dp/B0HR22G39N)
- [Databricks Genie & Ontology](https://www.amazon.com/dp/B0HSLNZZGW)
- [Building Production Agentic Solutions on Databricks](https://www.amazon.com/dp/B0HPWNDSDM)

All books by Khokan Sarkar: [search Amazon](https://www.amazon.com/s?k=Khokan+Sarkar+Databricks)

## Licence

The code in this repository is under the [MIT licence](LICENSE). The book's text, diagrams, cover and the images in `docs/images` are © 2027 Khokan Sarkar, all rights reserved.

Databricks, Delta Lake, Unity Catalog, MLflow and other product names are trademarks of their owners. This is an independent book and repository, not endorsed by Databricks, Inc. Acme is a fictional company.
