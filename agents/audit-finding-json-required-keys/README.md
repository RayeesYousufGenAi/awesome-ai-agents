# Audit Finding Json Required Keys

Analyze audit-finding JSON records with declared fields finding_id, severity, status. Report missing required keys. Interpret only computed evidence.

Input: JSON array of objects. Declared fields: finding_id, severity, status. Reported indices are zero-based. Run from repository root: `pip install -r agents/audit-finding-json-required-keys/requirements.txt` and `streamlit run agents/audit-finding-json-required-keys/app.py`. Local analysis needs no credentials; optional AI interpretation shares computed results. Shared engine variant, not autonomous. CI pending.

Awesome AI Agents • Curated by Rayees Yousuf.
