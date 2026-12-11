# Deployment Record Json Identifier Format

Analyze deployment-record JSON records with declared fields deployment_id, environment, version. Report missing or non-string identifiers. Interpret only computed evidence.

Input: JSON array of objects. Declared fields: deployment_id, environment, version. Reported indices are zero-based. Run from repository root: `pip install -r agents/deployment-record-json-identifier-format/requirements.txt` and `streamlit run agents/deployment-record-json-identifier-format/app.py`. Local analysis needs no credentials; optional AI interpretation shares computed results. Shared engine variant, not autonomous. CI pending.

Awesome AI Agents • Curated by Rayees Yousuf.
