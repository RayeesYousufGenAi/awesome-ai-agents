# Accounts Payable Status Consistency Check

Review supplier invoice records using these fields: invoice number, purchase order, amount, currency, due date. Reference criteria: approved purchase order and receiving record. Compare recorded status with documented completion evidence and flag contradictions. Cite supplied record identifiers, separate observations from assumptions, and do not invent missing evidence.

Run from repository root: `pip install -r agents/accounts-payable-status-consistency-check/requirements.txt` and `streamlit run agents/accounts-payable-status-consistency-check/app.py`. Select Ollama or OpenAI. This is a domain-configured variant of a shared review workflow, not a distinct algorithm or autonomous integration. Verify outputs manually. CI pending.

Awesome AI Agents • Curated by Rayees Yousuf.
