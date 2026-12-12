# Advertising Campaign Csv Date Validation

Analyze advertising-campaign CSV records with identifier campaign_id, numeric field spend, and date field report_date. Identify rows with invalid ISO calendar dates. Interpret only calculated evidence.

Required CSV headers: `campaign_id,spend,report_date`. Dates use YYYY-MM-DD. Numeric values are bounded; no automatic correction or deletion. Run from repository root: `pip install -r agents/advertising-campaign-csv-date-validation/requirements.txt` and `streamlit run agents/advertising-campaign-csv-date-validation/app.py`. Local analysis requires no API key. Optional AI interpretation shares calculated results. Domain-configured variant of a shared deterministic engine; not autonomous. CI pending.

Awesome AI Agents • Curated by Rayees Yousuf.
