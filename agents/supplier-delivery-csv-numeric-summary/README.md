# Supplier Delivery Csv Numeric Summary

Analyze supplier-delivery CSV records with identifier delivery_id, numeric field quantity, and date field receipt_date. Calculate count, sum, minimum, maximum and mean of numeric values. Interpret only calculated evidence.

Required CSV headers: `delivery_id,quantity,receipt_date`. Dates use YYYY-MM-DD. Numeric values are bounded; no automatic correction or deletion. Run from repository root: `pip install -r agents/supplier-delivery-csv-numeric-summary/requirements.txt` and `streamlit run agents/supplier-delivery-csv-numeric-summary/app.py`. Local analysis requires no API key. Optional AI interpretation shares calculated results. Domain-configured variant of a shared deterministic engine; not autonomous. CI pending.

Awesome AI Agents • Curated by Rayees Yousuf.
