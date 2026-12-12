# Supplier Delivery Csv Invalid Numbers

Analyze supplier-delivery CSV records with identifier delivery_id, numeric field quantity, and date field receipt_date. Identify rows with invalid or nonfinite numeric values. Interpret only calculated evidence.

Required CSV headers: `delivery_id,quantity,receipt_date`. Dates use YYYY-MM-DD. Numeric values are bounded; no automatic correction or deletion. Run from repository root: `pip install -r agents/supplier-delivery-csv-invalid-numbers/requirements.txt` and `streamlit run agents/supplier-delivery-csv-invalid-numbers/app.py`. Local analysis requires no API key. Optional AI interpretation shares calculated results. Domain-configured variant of a shared deterministic engine; not autonomous. CI pending.

Awesome AI Agents • Curated by Rayees Yousuf.
