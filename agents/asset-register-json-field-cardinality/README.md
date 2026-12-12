# Asset Register Json Field Cardinality

Analyze asset-register JSON records with declared fields asset_id, serial_number, custodian. Count distinct values per required field. Interpret only computed evidence.

Input: JSON array of objects. Declared fields: asset_id, serial_number, custodian. Reported indices are zero-based. Run from repository root: `pip install -r agents/asset-register-json-field-cardinality/requirements.txt` and `streamlit run agents/asset-register-json-field-cardinality/app.py`. Local analysis needs no credentials; optional AI interpretation shares computed results. Shared engine variant, not autonomous. CI pending.

Awesome AI Agents • Curated by Rayees Yousuf.
