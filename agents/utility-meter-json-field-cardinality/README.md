# Utility Meter Json Field Cardinality

Analyze utility-meter JSON records with declared fields meter_id, unit, location. Count distinct values per required field. Interpret only computed evidence.

Input: JSON array of objects. Declared fields: meter_id, unit, location. Reported indices are zero-based. Run from repository root: `pip install -r agents/utility-meter-json-field-cardinality/requirements.txt` and `streamlit run agents/utility-meter-json-field-cardinality/app.py`. Local analysis needs no credentials; optional AI interpretation shares computed results. Shared engine variant, not autonomous. CI pending.

Awesome AI Agents • Curated by Rayees Yousuf.
