# Utility Reading Csv Date Validation

Analyze utility-reading CSV records with identifier meter_id, numeric field consumption, and date field reading_date. Identify rows with invalid ISO calendar dates. Interpret only calculated evidence.

Required CSV headers: `meter_id,consumption,reading_date`. Dates use YYYY-MM-DD. Numeric values are bounded; no automatic correction or deletion. Run from repository root: `pip install -r agents/utility-reading-csv-date-validation/requirements.txt` and `streamlit run agents/utility-reading-csv-date-validation/app.py`. Local analysis requires no API key. Optional AI interpretation shares calculated results. Domain-configured variant of a shared deterministic engine; not autonomous. CI pending.

Awesome AI Agents • Curated by Rayees Yousuf.
