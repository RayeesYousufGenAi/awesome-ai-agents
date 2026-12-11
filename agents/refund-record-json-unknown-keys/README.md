# Refund Record Json Unknown Keys

Analyze refund-record JSON records with declared fields refund_id, amount, reason. Report keys outside the declared field set. Interpret only computed evidence.

Input: JSON array of objects. Declared fields: refund_id, amount, reason. Reported indices are zero-based. Run from repository root: `pip install -r agents/refund-record-json-unknown-keys/requirements.txt` and `streamlit run agents/refund-record-json-unknown-keys/app.py`. Local analysis needs no credentials; optional AI interpretation shares computed results. Shared engine variant, not autonomous. CI pending.

Awesome AI Agents • Curated by Rayees Yousuf.
