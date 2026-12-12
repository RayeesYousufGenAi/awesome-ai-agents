# Cloud Resource Csv Numeric Summary

Analyze cloud-resource CSV records with identifier resource_id, numeric field monthly_cost, and date field record_date. Calculate count, sum, minimum, maximum and mean of numeric values. Interpret only calculated evidence.

Required CSV headers: `resource_id,monthly_cost,record_date`. Dates use YYYY-MM-DD. Numeric values are bounded; no automatic correction or deletion. Run from repository root: `pip install -r agents/cloud-resource-csv-numeric-summary/requirements.txt` and `streamlit run agents/cloud-resource-csv-numeric-summary/app.py`. Local analysis requires no API key. Optional AI interpretation shares calculated results. Domain-configured variant of a shared deterministic engine; not autonomous. CI pending.

Awesome AI Agents • Curated by Rayees Yousuf.
