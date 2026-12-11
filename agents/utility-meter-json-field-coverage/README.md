# Utility Meter Json Field Coverage

Analyze utility-meter JSON records with declared fields meter_id, unit, location. Calculate presence counts for each required field. Interpret only computed evidence.

Input: JSON array of objects. Declared fields: meter_id, unit, location. Reported indices are zero-based. Run from repository root: `pip install -r agents/utility-meter-json-field-coverage/requirements.txt` and `streamlit run agents/utility-meter-json-field-coverage/app.py`. Local analysis needs no credentials; optional AI interpretation shares computed results. Shared engine variant, not autonomous. CI pending.

Awesome AI Agents • Curated by Rayees Yousuf.
