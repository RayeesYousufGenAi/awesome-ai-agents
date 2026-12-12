# Payment Record Json Empty Strings

Analyze payment-record JSON records with declared fields payment_id, amount, currency. Report empty or whitespace-only required strings. Interpret only computed evidence.

Input: JSON array of objects. Declared fields: payment_id, amount, currency. Reported indices are zero-based. Run from repository root: `pip install -r agents/payment-record-json-empty-strings/requirements.txt` and `streamlit run agents/payment-record-json-empty-strings/app.py`. Local analysis needs no credentials; optional AI interpretation shares computed results. Shared engine variant, not autonomous. CI pending.

Awesome AI Agents • Curated by Rayees Yousuf.
