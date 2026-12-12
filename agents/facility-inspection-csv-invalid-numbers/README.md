# Facility Inspection Csv Invalid Numbers

Analyze facility-inspection CSV records with identifier inspection_id, numeric field finding_count, and date field inspection_date. Identify rows with invalid or nonfinite numeric values. Interpret only calculated evidence.

Required CSV headers: `inspection_id,finding_count,inspection_date`. Dates use YYYY-MM-DD. Numeric values are bounded; no automatic correction or deletion. Run from repository root: `pip install -r agents/facility-inspection-csv-invalid-numbers/requirements.txt` and `streamlit run agents/facility-inspection-csv-invalid-numbers/app.py`. Local analysis requires no API key. Optional AI interpretation shares calculated results. Domain-configured variant of a shared deterministic engine; not autonomous. CI pending.

Awesome AI Agents • Curated by Rayees Yousuf.
