# Access Policy Json Field Coverage

Analyze access-policy JSON records with declared fields policy_id, resource, permission. Calculate presence counts for each required field. Interpret only computed evidence.

Input: JSON array of objects. Declared fields: policy_id, resource, permission. Reported indices are zero-based. Run from repository root: `pip install -r agents/access-policy-json-field-coverage/requirements.txt` and `streamlit run agents/access-policy-json-field-coverage/app.py`. Local analysis needs no credentials; optional AI interpretation shares computed results. Shared engine variant, not autonomous. CI pending.

Awesome AI Agents • Curated by Rayees Yousuf.
