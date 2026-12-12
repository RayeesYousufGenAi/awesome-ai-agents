# Ecommerce Approval Evidence Check

Review product return record records using these fields: order ID, item, reason, condition, refund status. Reference criteria: return policy and order evidence. Map each approval requirement to supplied evidence and flag unverified approvals. Cite supplied record identifiers, separate observations from assumptions, and do not invent missing evidence.

Run from repository root: `pip install -r agents/ecommerce-approval-evidence-check/requirements.txt` and `streamlit run agents/ecommerce-approval-evidence-check/app.py`. Select Ollama or OpenAI. This is a domain-configured variant of a shared review workflow, not a distinct algorithm or autonomous integration. Verify outputs manually. CI pending.

Awesome AI Agents • Curated by Rayees Yousuf.
