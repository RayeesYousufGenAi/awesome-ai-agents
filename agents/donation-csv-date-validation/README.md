# Donation Csv Date Validation

Analyze donation CSV records with identifier donation_id, numeric field amount, and date field donation_date. Identify rows with invalid ISO calendar dates. Interpret only calculated evidence.

Required CSV headers: `donation_id,amount,donation_date`. Dates use YYYY-MM-DD. Numeric values are bounded; no automatic correction or deletion. Run from repository root: `pip install -r agents/donation-csv-date-validation/requirements.txt` and `streamlit run agents/donation-csv-date-validation/app.py`. Local analysis requires no API key. Optional AI interpretation shares calculated results. Domain-configured variant of a shared deterministic engine; not autonomous. CI pending.

Awesome AI Agents • Curated by Rayees Yousuf.
