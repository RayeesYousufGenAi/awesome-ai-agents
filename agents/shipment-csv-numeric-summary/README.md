# Shipment Csv Numeric Summary

Analyze shipment CSV records with identifier shipment_id, numeric field weight, and date field dispatch_date. Calculate count, sum, minimum, maximum and mean of numeric values. Interpret only calculated evidence.

Required CSV headers: `shipment_id,weight,dispatch_date`. Dates use YYYY-MM-DD. Numeric values are bounded; no automatic correction or deletion. Run from repository root: `pip install -r agents/shipment-csv-numeric-summary/requirements.txt` and `streamlit run agents/shipment-csv-numeric-summary/app.py`. Local analysis requires no API key. Optional AI interpretation shares calculated results. Domain-configured variant of a shared deterministic engine; not autonomous. CI pending.

Awesome AI Agents • Curated by Rayees Yousuf.
