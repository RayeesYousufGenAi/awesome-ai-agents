# Service Request Json Unknown Keys

Analyze service-request JSON records with declared fields request_id, priority, status. Report keys outside the declared field set. Interpret only computed evidence.

Input: JSON array of objects. Declared fields: request_id, priority, status. Reported indices are zero-based. Run from repository root: `pip install -r agents/service-request-json-unknown-keys/requirements.txt` and `streamlit run agents/service-request-json-unknown-keys/app.py`. Local analysis needs no credentials; optional AI interpretation shares computed results. Shared engine variant, not autonomous. CI pending.

Awesome AI Agents • Curated by Rayees Yousuf.
