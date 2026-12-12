# Inventory Csv Numeric Summary

Analyze inventory CSV records with identifier sku, numeric field stock, and date field count_date. Calculate count, sum, minimum, maximum and mean of numeric values. Interpret only calculated evidence.

Required CSV headers: `sku,stock,count_date`. Dates use YYYY-MM-DD. Numeric values are bounded; no automatic correction or deletion. Run from repository root: `pip install -r agents/inventory-csv-numeric-summary/requirements.txt` and `streamlit run agents/inventory-csv-numeric-summary/app.py`. Local analysis requires no API key. Optional AI interpretation shares calculated results. Domain-configured variant of a shared deterministic engine; not autonomous. CI pending.

Awesome AI Agents • Curated by Rayees Yousuf.
