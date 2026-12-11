# Transport Status Consistency Check

Review freight consignment records using these fields: consignment ID, origin, destination, promised date. Reference criteria: shipping agreement and dispatch records. Compare recorded status with documented completion evidence and flag contradictions. Cite supplied record identifiers, separate observations from assumptions, and do not invent missing evidence.

Run from repository root: `pip install -r agents/transport-status-consistency-check/requirements.txt` and `streamlit run agents/transport-status-consistency-check/app.py`. Select Ollama or OpenAI. This is a domain-configured variant of a shared review workflow, not a distinct algorithm or autonomous integration. Verify outputs manually. CI pending.

Awesome AI Agents • Curated by Rayees Yousuf.
