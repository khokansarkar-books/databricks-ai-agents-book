# Building AI Agents on Databricks (January 2027 edition)
# 12.5 Hands-on: read and open tickets with approval — Step 2 — A small helper that calls through the proxy
# As printed in the book. See ERRATA.md for corrections.

import requests
from databricks.sdk import WorkspaceClient

w = WorkspaceClient()
PROXY = f"{w.config.host}/api/2.0/unity-catalog/connections/ticketing_api/proxy"

def call_ticketing(method: str, path: str, json: dict | None = None,
                   extra_headers: dict | None = None) -> dict:
    headers = {**w.config.authenticate(), "Content-Type": "application/json",
               **(extra_headers or {})}
    resp = requests.request(method, f"{PROXY}{path}", headers=headers, json=json, timeout=10)
    resp.raise_for_status()
    return resp.json()
