# Data Governance Duplicate Record Screen

Review data access request records using these fields: request ID, dataset, purpose, approval, expiry. Reference criteria: access policy and authorized scope. Identify possible duplicate records using supplied identifiers and relevant matching fields; do not automatically delete records. Cite supplied record identifiers, separate observations from assumptions, and do not invent missing evidence.

Run from repository root: `pip install -r agents/data-governance-duplicate-record-screen/requirements.txt` and `streamlit run agents/data-governance-duplicate-record-screen/app.py`. Select Ollama or OpenAI. This is a domain-configured variant of a shared review workflow, not a distinct algorithm or autonomous integration. Verify outputs manually. CI pending.

Awesome AI Agents • Curated by Rayees Yousuf.
