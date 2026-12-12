# Delivery Record Json Unknown Keys

Analyze delivery-record JSON records with declared fields delivery_id, tracking_number, status. Report keys outside the declared field set. Interpret only computed evidence.

Input: JSON array of objects. Declared fields: delivery_id, tracking_number, status. Reported indices are zero-based. Run from repository root: `pip install -r agents/delivery-record-json-unknown-keys/requirements.txt` and `streamlit run agents/delivery-record-json-unknown-keys/app.py`. Local analysis needs no credentials; optional AI interpretation shares computed results. Shared engine variant, not autonomous. CI pending.

Awesome AI Agents • Curated by Rayees Yousuf.
