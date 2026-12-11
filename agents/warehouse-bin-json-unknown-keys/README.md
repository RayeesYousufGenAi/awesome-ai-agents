# Warehouse Bin Json Unknown Keys

Analyze warehouse-bin JSON records with declared fields bin_id, zone, capacity. Report keys outside the declared field set. Interpret only computed evidence.

Input: JSON array of objects. Declared fields: bin_id, zone, capacity. Reported indices are zero-based. Run from repository root: `pip install -r agents/warehouse-bin-json-unknown-keys/requirements.txt` and `streamlit run agents/warehouse-bin-json-unknown-keys/app.py`. Local analysis needs no credentials; optional AI interpretation shares computed results. Shared engine variant, not autonomous. CI pending.

Awesome AI Agents • Curated by Rayees Yousuf.
