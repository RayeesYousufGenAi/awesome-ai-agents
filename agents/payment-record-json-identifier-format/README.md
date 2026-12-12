# Payment Record Json Identifier Format

Analyze payment-record JSON records with declared fields payment_id, amount, currency. Report missing or non-string identifiers. Interpret only computed evidence.

Input: JSON array of objects. Declared fields: payment_id, amount, currency. Reported indices are zero-based. Run from repository root: `pip install -r agents/payment-record-json-identifier-format/requirements.txt` and `streamlit run agents/payment-record-json-identifier-format/app.py`. Local analysis needs no credentials; optional AI interpretation shares computed results. Shared engine variant, not autonomous. CI pending.

Awesome AI Agents • Curated by Rayees Yousuf.
