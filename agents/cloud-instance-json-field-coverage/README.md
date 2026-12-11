# Cloud Instance Json Field Coverage

Analyze cloud-instance JSON records with declared fields instance_id, region, instance_type. Calculate presence counts for each required field. Interpret only computed evidence.

Input: JSON array of objects. Declared fields: instance_id, region, instance_type. Reported indices are zero-based. Run from repository root: `pip install -r agents/cloud-instance-json-field-coverage/requirements.txt` and `streamlit run agents/cloud-instance-json-field-coverage/app.py`. Local analysis needs no credentials; optional AI interpretation shares computed results. Shared engine variant, not autonomous. CI pending.

Awesome AI Agents • Curated by Rayees Yousuf.
