# Sales Order Csv Numeric Summary

Analyze sales-order CSV records with identifier order_id, numeric field order_value, and date field order_date. Calculate count, sum, minimum, maximum and mean of numeric values. Interpret only calculated evidence.

Required CSV headers: `order_id,order_value,order_date`. Dates use YYYY-MM-DD. Numeric values are bounded; no automatic correction or deletion. Run from repository root: `pip install -r agents/sales-order-csv-numeric-summary/requirements.txt` and `streamlit run agents/sales-order-csv-numeric-summary/app.py`. Local analysis requires no API key. Optional AI interpretation shares calculated results. Domain-configured variant of a shared deterministic engine; not autonomous. CI pending.

Awesome AI Agents • Curated by Rayees Yousuf.
