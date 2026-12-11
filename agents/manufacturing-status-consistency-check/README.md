# Manufacturing Status Consistency Check

Review production batch records using these fields: batch ID, input quantity, output quantity, inspection status. Reference criteria: production specification and quality plan. Compare recorded status with documented completion evidence and flag contradictions. Cite supplied record identifiers, separate observations from assumptions, and do not invent missing evidence.

Run from repository root: `pip install -r agents/manufacturing-status-consistency-check/requirements.txt` and `streamlit run agents/manufacturing-status-consistency-check/app.py`. Select Ollama or OpenAI. This is a domain-configured variant of a shared review workflow, not a distinct algorithm or autonomous integration. Verify outputs manually. CI pending.

Awesome AI Agents • Curated by Rayees Yousuf.
