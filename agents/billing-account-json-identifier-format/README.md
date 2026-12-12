# Billing Account Json Identifier Format

Analyze billing-account JSON records with declared fields account_id, plan, currency. Report missing or non-string identifiers. Interpret only computed evidence.

Input: JSON array of objects. Declared fields: account_id, plan, currency. Reported indices are zero-based. Run from repository root: `pip install -r agents/billing-account-json-identifier-format/requirements.txt` and `streamlit run agents/billing-account-json-identifier-format/app.py`. Local analysis needs no credentials; optional AI interpretation shares computed results. Shared engine variant, not autonomous. CI pending.

Awesome AI Agents • Curated by Rayees Yousuf.
