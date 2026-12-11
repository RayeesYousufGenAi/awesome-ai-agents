# Vehicle Trip Csv Invalid Numbers

Analyze vehicle-trip CSV records with identifier trip_id, numeric field distance, and date field trip_date. Identify rows with invalid or nonfinite numeric values. Interpret only calculated evidence.

Required CSV headers: `trip_id,distance,trip_date`. Dates use YYYY-MM-DD. Numeric values are bounded; no automatic correction or deletion. Run from repository root: `pip install -r agents/vehicle-trip-csv-invalid-numbers/requirements.txt` and `streamlit run agents/vehicle-trip-csv-invalid-numbers/app.py`. Local analysis requires no API key. Optional AI interpretation shares calculated results. Domain-configured variant of a shared deterministic engine; not autonomous. CI pending.

Awesome AI Agents • Curated by Rayees Yousuf.
