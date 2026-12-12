# Data Governance Reference Reconciliation

Review data access request records using these fields: request ID, dataset, purpose, approval, expiry. Reference criteria: access policy and authorized scope. Match identifiers to the supplied reference records and list unmatched or ambiguous links. Cite supplied record identifiers, separate observations from assumptions, and do not invent missing evidence.

Run from repository root: `pip install -r agents/data-governance-reference-reconciliation/requirements.txt` and `streamlit run agents/data-governance-reference-reconciliation/app.py`. Select Ollama or OpenAI. This is a domain-configured variant of a shared review workflow, not a distinct algorithm or autonomous integration. Verify outputs manually. CI pending.

Awesome AI Agents • Curated by Rayees Yousuf.
