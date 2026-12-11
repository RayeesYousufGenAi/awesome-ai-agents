# Refund Record Json Identifier Format

Analyze refund-record JSON records with declared fields refund_id, amount, reason. Report missing or non-string identifiers. Interpret only computed evidence.

Input: JSON array of objects. Declared fields: refund_id, amount, reason. Reported indices are zero-based. Run from repository root: `pip install -r agents/refund-record-json-identifier-format/requirements.txt` and `streamlit run agents/refund-record-json-identifier-format/app.py`. Local analysis needs no credentials; optional AI interpretation shares computed results. Shared engine variant, not autonomous. CI pending.

Awesome AI Agents • Curated by Rayees Yousuf.
