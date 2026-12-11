# Grant Payment Csv Duplicate Identifiers

Analyze grant-payment CSV records with identifier payment_id, numeric field amount, and date field payment_date. Count duplicate record identifiers. Interpret only calculated evidence.

Required CSV headers: `payment_id,amount,payment_date`. Dates use YYYY-MM-DD. Numeric values are bounded; no automatic correction or deletion. Run from repository root: `pip install -r agents/grant-payment-csv-duplicate-identifiers/requirements.txt` and `streamlit run agents/grant-payment-csv-duplicate-identifiers/app.py`. Local analysis requires no API key. Optional AI interpretation shares calculated results. Domain-configured variant of a shared deterministic engine; not autonomous. CI pending.

Awesome AI Agents • Curated by Rayees Yousuf.
