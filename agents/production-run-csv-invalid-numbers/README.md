# Production Run Csv Invalid Numbers

Analyze production-run CSV records with identifier batch_id, numeric field output_units, and date field production_date. Identify rows with invalid or nonfinite numeric values. Interpret only calculated evidence.

Required CSV headers: `batch_id,output_units,production_date`. Dates use YYYY-MM-DD. Numeric values are bounded; no automatic correction or deletion. Run from repository root: `pip install -r agents/production-run-csv-invalid-numbers/requirements.txt` and `streamlit run agents/production-run-csv-invalid-numbers/app.py`. Local analysis requires no API key. Optional AI interpretation shares calculated results. Domain-configured variant of a shared deterministic engine; not autonomous. CI pending.

Awesome AI Agents • Curated by Rayees Yousuf.
