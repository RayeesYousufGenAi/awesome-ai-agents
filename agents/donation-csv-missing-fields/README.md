# Donation Csv Missing Fields

Analyze donation CSV records with identifier donation_id, numeric field amount, and date field donation_date. Report missing values in required columns. Interpret only calculated evidence.

Required CSV headers: `donation_id,amount,donation_date`. Dates use YYYY-MM-DD. Numeric values are bounded; no automatic correction or deletion. Run from repository root: `pip install -r agents/donation-csv-missing-fields/requirements.txt` and `streamlit run agents/donation-csv-missing-fields/app.py`. Local analysis requires no API key. Optional AI interpretation shares calculated results. Domain-configured variant of a shared deterministic engine; not autonomous. CI pending.

Awesome AI Agents • Curated by Rayees Yousuf.
