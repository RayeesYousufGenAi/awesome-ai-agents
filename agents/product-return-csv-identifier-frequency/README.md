# Product Return Csv Identifier Frequency

Analyze product-return CSV records with identifier return_id, numeric field refund_amount, and date field return_date. Count records per identifier. Interpret only calculated evidence.

Required CSV headers: `return_id,refund_amount,return_date`. Dates use YYYY-MM-DD. Numeric values are bounded; no automatic correction or deletion. Run from repository root: `pip install -r agents/product-return-csv-identifier-frequency/requirements.txt` and `streamlit run agents/product-return-csv-identifier-frequency/app.py`. Local analysis requires no API key. Optional AI interpretation shares calculated results. Domain-configured variant of a shared deterministic engine; not autonomous. CI pending.

Awesome AI Agents • Curated by Rayees Yousuf.
