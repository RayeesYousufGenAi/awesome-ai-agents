# Maintenance Record Json Required Keys

Analyze maintenance-record JSON records with declared fields work_order_id, asset_id, status. Report missing required keys. Interpret only computed evidence.

Input: JSON array of objects. Declared fields: work_order_id, asset_id, status. Reported indices are zero-based. Run from repository root: `pip install -r agents/maintenance-record-json-required-keys/requirements.txt` and `streamlit run agents/maintenance-record-json-required-keys/app.py`. Local analysis needs no credentials; optional AI interpretation shares computed results. Shared engine variant, not autonomous. CI pending.

Awesome AI Agents • Curated by Rayees Yousuf.
