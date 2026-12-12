# Warehouse Bin Json Field Cardinality

Analyze warehouse-bin JSON records with declared fields bin_id, zone, capacity. Count distinct values per required field. Interpret only computed evidence.

Input: JSON array of objects. Declared fields: bin_id, zone, capacity. Reported indices are zero-based. Run from repository root: `pip install -r agents/warehouse-bin-json-field-cardinality/requirements.txt` and `streamlit run agents/warehouse-bin-json-field-cardinality/app.py`. Local analysis needs no credentials; optional AI interpretation shares computed results. Shared engine variant, not autonomous. CI pending.

Awesome AI Agents • Curated by Rayees Yousuf.
