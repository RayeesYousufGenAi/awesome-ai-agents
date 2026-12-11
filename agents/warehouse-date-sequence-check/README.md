# Warehouse Date Sequence Check

Review goods receipt records using these fields: receipt reference, SKU, quantity, location, date. Reference criteria: purchase order and delivery documentation. Check chronological ordering and flag dates that contradict documented event sequence. Cite supplied record identifiers, separate observations from assumptions, and do not invent missing evidence.

Run from repository root: `pip install -r agents/warehouse-date-sequence-check/requirements.txt` and `streamlit run agents/warehouse-date-sequence-check/app.py`. Select Ollama or OpenAI. This is a domain-configured variant of a shared review workflow, not a distinct algorithm or autonomous integration. Verify outputs manually. CI pending.

Awesome AI Agents • Curated by Rayees Yousuf.
