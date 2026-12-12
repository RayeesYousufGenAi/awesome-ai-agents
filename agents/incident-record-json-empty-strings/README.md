# Incident Record Json Empty Strings

Analyze incident-record JSON records with declared fields incident_id, severity, owner. Report empty or whitespace-only required strings. Interpret only computed evidence.

Input: JSON array of objects. Declared fields: incident_id, severity, owner. Reported indices are zero-based. Run from repository root: `pip install -r agents/incident-record-json-empty-strings/requirements.txt` and `streamlit run agents/incident-record-json-empty-strings/app.py`. Local analysis needs no credentials; optional AI interpretation shares computed results. Shared engine variant, not autonomous. CI pending.

Awesome AI Agents • Curated by Rayees Yousuf.
