# Purchase Order Csv Date Range

Analyze purchase-order CSV records with identifier po_id, numeric field quantity, and date field delivery_date. Report earliest and latest valid dates. Interpret only calculated evidence.

Required CSV headers: `po_id,quantity,delivery_date`. Dates use YYYY-MM-DD. Numeric values are bounded; no automatic correction or deletion. Run from repository root: `pip install -r agents/purchase-order-csv-date-range/requirements.txt` and `streamlit run agents/purchase-order-csv-date-range/app.py`. Local analysis requires no API key. Optional AI interpretation shares calculated results. Domain-configured variant of a shared deterministic engine; not autonomous. CI pending.

Awesome AI Agents • Curated by Rayees Yousuf.
