# Equipment Service Csv Invalid Numbers

Analyze equipment-service CSV records with identifier asset_id, numeric field service_cost, and date field service_date. Identify rows with invalid or nonfinite numeric values. Interpret only calculated evidence.

Required CSV headers: `asset_id,service_cost,service_date`. Dates use YYYY-MM-DD. Numeric values are bounded; no automatic correction or deletion. Run from repository root: `pip install -r agents/equipment-service-csv-invalid-numbers/requirements.txt` and `streamlit run agents/equipment-service-csv-invalid-numbers/app.py`. Local analysis requires no API key. Optional AI interpretation shares calculated results. Domain-configured variant of a shared deterministic engine; not autonomous. CI pending.

Awesome AI Agents • Curated by Rayees Yousuf.
