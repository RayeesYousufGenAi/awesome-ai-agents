# Api Endpoint Json Field Cardinality

Analyze api-endpoint JSON records with declared fields endpoint_id, method, path. Count distinct values per required field. Interpret only computed evidence.

Input: JSON array of objects. Declared fields: endpoint_id, method, path. Reported indices are zero-based. Run from repository root: `pip install -r agents/api-endpoint-json-field-cardinality/requirements.txt` and `streamlit run agents/api-endpoint-json-field-cardinality/app.py`. Local analysis needs no credentials; optional AI interpretation shares computed results. Shared engine variant, not autonomous. CI pending.

Awesome AI Agents • Curated by Rayees Yousuf.
