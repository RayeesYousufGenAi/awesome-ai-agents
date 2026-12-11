# Retail Transaction Csv Date Validation

Analyze retail-transaction CSV records with identifier transaction_id, numeric field total, and date field transaction_date. Identify rows with invalid ISO calendar dates. Interpret only calculated evidence.

Required CSV headers: `transaction_id,total,transaction_date`. Dates use YYYY-MM-DD. Numeric values are bounded; no automatic correction or deletion. Run from repository root: `pip install -r agents/retail-transaction-csv-date-validation/requirements.txt` and `streamlit run agents/retail-transaction-csv-date-validation/app.py`. Local analysis requires no API key. Optional AI interpretation shares calculated results. Domain-configured variant of a shared deterministic engine; not autonomous. CI pending.

Awesome AI Agents • Curated by Rayees Yousuf.
