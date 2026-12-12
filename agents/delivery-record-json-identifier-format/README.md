# Delivery Record Json Identifier Format

Analyze delivery-record JSON records with declared fields delivery_id, tracking_number, status. Report missing or non-string identifiers. Interpret only computed evidence.

Input: JSON array of objects. Declared fields: delivery_id, tracking_number, status. Reported indices are zero-based. Run from repository root: `pip install -r agents/delivery-record-json-identifier-format/requirements.txt` and `streamlit run agents/delivery-record-json-identifier-format/app.py`. Local analysis needs no credentials; optional AI interpretation shares computed results. Shared engine variant, not autonomous. CI pending.

Awesome AI Agents • Curated by Rayees Yousuf.
