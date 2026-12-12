# Data Governance Approval Evidence Check

Review data access request records using these fields: request ID, dataset, purpose, approval, expiry. Reference criteria: access policy and authorized scope. Map each approval requirement to supplied evidence and flag unverified approvals. Cite supplied record identifiers, separate observations from assumptions, and do not invent missing evidence.

Run from repository root: `pip install -r agents/data-governance-approval-evidence-check/requirements.txt` and `streamlit run agents/data-governance-approval-evidence-check/app.py`. Select Ollama or OpenAI. This is a domain-configured variant of a shared review workflow, not a distinct algorithm or autonomous integration. Verify outputs manually. CI pending.

Awesome AI Agents • Curated by Rayees Yousuf.
