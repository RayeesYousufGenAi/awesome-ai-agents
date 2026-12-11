# Payment Record Json Unknown Keys

Analyze payment-record JSON records with declared fields payment_id, amount, currency. Report keys outside the declared field set. Interpret only computed evidence.

Input: JSON array of objects. Declared fields: payment_id, amount, currency. Reported indices are zero-based. Run from repository root: `pip install -r agents/payment-record-json-unknown-keys/requirements.txt` and `streamlit run agents/payment-record-json-unknown-keys/app.py`. Local analysis needs no credentials; optional AI interpretation shares computed results. Shared engine variant, not autonomous. CI pending.

Awesome AI Agents • Curated by Rayees Yousuf.
