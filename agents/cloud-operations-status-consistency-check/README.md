# Cloud Operations Status Consistency Check

Review cloud resource change records using these fields: resource ID, environment, change reference, owner. Reference criteria: approved change plan and resource policy. Compare recorded status with documented completion evidence and flag contradictions. Cite supplied record identifiers, separate observations from assumptions, and do not invent missing evidence.

Run from repository root: `pip install -r agents/cloud-operations-status-consistency-check/requirements.txt` and `streamlit run agents/cloud-operations-status-consistency-check/app.py`. Select Ollama or OpenAI. This is a domain-configured variant of a shared review workflow, not a distinct algorithm or autonomous integration. Verify outputs manually. CI pending.

Awesome AI Agents • Curated by Rayees Yousuf.
