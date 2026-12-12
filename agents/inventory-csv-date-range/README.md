# Inventory Csv Date Range

Analyze inventory CSV records with identifier sku, numeric field stock, and date field count_date. Report earliest and latest valid dates. Interpret only calculated evidence.

Required CSV headers: `sku,stock,count_date`. Dates use YYYY-MM-DD. Numeric values are bounded; no automatic correction or deletion. Run from repository root: `pip install -r agents/inventory-csv-date-range/requirements.txt` and `streamlit run agents/inventory-csv-date-range/app.py`. Local analysis requires no API key. Optional AI interpretation shares calculated results. Domain-configured variant of a shared deterministic engine; not autonomous. CI pending.

Awesome AI Agents • Curated by Rayees Yousuf.
