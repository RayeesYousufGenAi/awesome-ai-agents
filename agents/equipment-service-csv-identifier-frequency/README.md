# Equipment Service Csv Identifier Frequency

Analyze equipment-service CSV records with identifier asset_id, numeric field service_cost, and date field service_date. Count records per identifier. Interpret only calculated evidence.

Required CSV headers: `asset_id,service_cost,service_date`. Dates use YYYY-MM-DD. Numeric values are bounded; no automatic correction or deletion. Run from repository root: `pip install -r agents/equipment-service-csv-identifier-frequency/requirements.txt` and `streamlit run agents/equipment-service-csv-identifier-frequency/app.py`. Local analysis requires no API key. Optional AI interpretation shares calculated results. Domain-configured variant of a shared deterministic engine; not autonomous. CI pending.

Awesome AI Agents • Curated by Rayees Yousuf.
