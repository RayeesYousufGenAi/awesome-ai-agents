# Service Request Json Duplicate Ids

Analyze service-request JSON records with declared fields request_id, priority, status. Report repeated identifiers. Interpret only computed evidence.

Input: JSON array of objects. Declared fields: request_id, priority, status. Reported indices are zero-based. Run from repository root: `pip install -r agents/service-request-json-duplicate-ids/requirements.txt` and `streamlit run agents/service-request-json-duplicate-ids/app.py`. Local analysis needs no credentials; optional AI interpretation shares computed results. Shared engine variant, not autonomous. CI pending.

Awesome AI Agents • Curated by Rayees Yousuf.
