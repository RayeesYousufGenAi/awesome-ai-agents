# Billing Account Json Required Keys

Analyze billing-account JSON records with declared fields account_id, plan, currency. Report missing required keys. Interpret only computed evidence.

Input: JSON array of objects. Declared fields: account_id, plan, currency. Reported indices are zero-based. Run from repository root: `pip install -r agents/billing-account-json-required-keys/requirements.txt` and `streamlit run agents/billing-account-json-required-keys/app.py`. Local analysis needs no credentials; optional AI interpretation shares computed results. Shared engine variant, not autonomous. CI pending.

Awesome AI Agents • Curated by Rayees Yousuf.
