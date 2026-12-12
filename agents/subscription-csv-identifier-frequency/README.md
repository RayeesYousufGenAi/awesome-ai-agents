# Subscription Csv Identifier Frequency

Analyze subscription CSV records with identifier subscription_id, numeric field monthly_fee, and date field renewal_date. Count records per identifier. Interpret only calculated evidence.

Required CSV headers: `subscription_id,monthly_fee,renewal_date`. Dates use YYYY-MM-DD. Numeric values are bounded; no automatic correction or deletion. Run from repository root: `pip install -r agents/subscription-csv-identifier-frequency/requirements.txt` and `streamlit run agents/subscription-csv-identifier-frequency/app.py`. Local analysis requires no API key. Optional AI interpretation shares calculated results. Domain-configured variant of a shared deterministic engine; not autonomous. CI pending.

Awesome AI Agents • Curated by Rayees Yousuf.
