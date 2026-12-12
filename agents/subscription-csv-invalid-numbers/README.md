# Subscription Csv Invalid Numbers

Analyze subscription CSV records with identifier subscription_id, numeric field monthly_fee, and date field renewal_date. Identify rows with invalid or nonfinite numeric values. Interpret only calculated evidence.

Required CSV headers: `subscription_id,monthly_fee,renewal_date`. Dates use YYYY-MM-DD. Numeric values are bounded; no automatic correction or deletion. Run from repository root: `pip install -r agents/subscription-csv-invalid-numbers/requirements.txt` and `streamlit run agents/subscription-csv-invalid-numbers/app.py`. Local analysis requires no API key. Optional AI interpretation shares calculated results. Domain-configured variant of a shared deterministic engine; not autonomous. CI pending.

Awesome AI Agents • Curated by Rayees Yousuf.
