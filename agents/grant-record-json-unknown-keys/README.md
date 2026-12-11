# Grant Record Json Unknown Keys

Analyze grant-record JSON records with declared fields grant_id, amount, purpose. Report keys outside the declared field set. Interpret only computed evidence.

Input: JSON array of objects. Declared fields: grant_id, amount, purpose. Reported indices are zero-based. Run from repository root: `pip install -r agents/grant-record-json-unknown-keys/requirements.txt` and `streamlit run agents/grant-record-json-unknown-keys/app.py`. Local analysis needs no credentials; optional AI interpretation shares computed results. Shared engine variant, not autonomous. CI pending.

Awesome AI Agents • Curated by Rayees Yousuf.
