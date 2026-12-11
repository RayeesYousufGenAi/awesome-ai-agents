# Accounts Payable Date Sequence Check

Review supplier invoice records using these fields: invoice number, purchase order, amount, currency, due date. Reference criteria: approved purchase order and receiving record. Check chronological ordering and flag dates that contradict documented event sequence. Cite supplied record identifiers, separate observations from assumptions, and do not invent missing evidence.

Run from repository root: `pip install -r agents/accounts-payable-date-sequence-check/requirements.txt` and `streamlit run agents/accounts-payable-date-sequence-check/app.py`. Select Ollama or OpenAI. This is a domain-configured variant of a shared review workflow, not a distinct algorithm or autonomous integration. Verify outputs manually. CI pending.

Awesome AI Agents • Curated by Rayees Yousuf.
