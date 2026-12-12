# Audit Finding Json Identifier Format

Analyze audit-finding JSON records with declared fields finding_id, severity, status. Report missing or non-string identifiers. Interpret only computed evidence.

Input: JSON array of objects. Declared fields: finding_id, severity, status. Reported indices are zero-based. Run from repository root: `pip install -r agents/audit-finding-json-identifier-format/requirements.txt` and `streamlit run agents/audit-finding-json-identifier-format/app.py`. Local analysis needs no credentials; optional AI interpretation shares computed results. Shared engine variant, not autonomous. CI pending.

Awesome AI Agents • Curated by Rayees Yousuf.
