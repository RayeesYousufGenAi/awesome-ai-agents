# Warehouse Transfer Csv Invalid Numbers

Analyze warehouse-transfer CSV records with identifier transfer_id, numeric field quantity, and date field transfer_date. Identify rows with invalid or nonfinite numeric values. Interpret only calculated evidence.

Required CSV headers: `transfer_id,quantity,transfer_date`. Dates use YYYY-MM-DD. Numeric values are bounded; no automatic correction or deletion. Run from repository root: `pip install -r agents/warehouse-transfer-csv-invalid-numbers/requirements.txt` and `streamlit run agents/warehouse-transfer-csv-invalid-numbers/app.py`. Local analysis requires no API key. Optional AI interpretation shares calculated results. Domain-configured variant of a shared deterministic engine; not autonomous. CI pending.

Awesome AI Agents • Curated by Rayees Yousuf.
