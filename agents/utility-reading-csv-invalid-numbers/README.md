# Utility Reading Csv Invalid Numbers

Analyze utility-reading CSV records with identifier meter_id, numeric field consumption, and date field reading_date. Identify rows with invalid or nonfinite numeric values. Interpret only calculated evidence.

Required CSV headers: `meter_id,consumption,reading_date`. Dates use YYYY-MM-DD. Numeric values are bounded; no automatic correction or deletion. Run from repository root: `pip install -r agents/utility-reading-csv-invalid-numbers/requirements.txt` and `streamlit run agents/utility-reading-csv-invalid-numbers/app.py`. Local analysis requires no API key. Optional AI interpretation shares calculated results. Domain-configured variant of a shared deterministic engine; not autonomous. CI pending.

Awesome AI Agents • Curated by Rayees Yousuf.
