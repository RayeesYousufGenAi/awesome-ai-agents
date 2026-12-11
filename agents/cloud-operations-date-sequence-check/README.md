# Cloud Operations Date Sequence Check

Review cloud resource change records using these fields: resource ID, environment, change reference, owner. Reference criteria: approved change plan and resource policy. Check chronological ordering and flag dates that contradict documented event sequence. Cite supplied record identifiers, separate observations from assumptions, and do not invent missing evidence.

Run from repository root: `pip install -r agents/cloud-operations-date-sequence-check/requirements.txt` and `streamlit run agents/cloud-operations-date-sequence-check/app.py`. Select Ollama or OpenAI. This is a domain-configured variant of a shared review workflow, not a distinct algorithm or autonomous integration. Verify outputs manually. CI pending.

Awesome AI Agents • Curated by Rayees Yousuf.
