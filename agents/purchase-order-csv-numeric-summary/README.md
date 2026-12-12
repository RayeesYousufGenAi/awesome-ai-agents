# Purchase Order Csv Numeric Summary

Analyze purchase-order CSV records with identifier po_id, numeric field quantity, and date field delivery_date. Calculate count, sum, minimum, maximum and mean of numeric values. Interpret only calculated evidence.

Required CSV headers: `po_id,quantity,delivery_date`. Dates use YYYY-MM-DD. Numeric values are bounded; no automatic correction or deletion. Run from repository root: `pip install -r agents/purchase-order-csv-numeric-summary/requirements.txt` and `streamlit run agents/purchase-order-csv-numeric-summary/app.py`. Local analysis requires no API key. Optional AI interpretation shares calculated results. Domain-configured variant of a shared deterministic engine; not autonomous. CI pending.

Awesome AI Agents • Curated by Rayees Yousuf.
