# Equipment Service Csv Numeric Summary

Analyze equipment-service CSV records with identifier asset_id, numeric field service_cost, and date field service_date. Calculate count, sum, minimum, maximum and mean of numeric values. Interpret only calculated evidence.

Required CSV headers: `asset_id,service_cost,service_date`. Dates use YYYY-MM-DD. Numeric values are bounded; no automatic correction or deletion. Run from repository root: `pip install -r agents/equipment-service-csv-numeric-summary/requirements.txt` and `streamlit run agents/equipment-service-csv-numeric-summary/app.py`. Local analysis requires no API key. Optional AI interpretation shares calculated results. Domain-configured variant of a shared deterministic engine; not autonomous. CI pending.

Awesome AI Agents • Curated by Rayees Yousuf.
