# Software Release Csv Numeric Summary

Analyze software-release CSV records with identifier release_id, numeric field defect_count, and date field release_date. Calculate count, sum, minimum, maximum and mean of numeric values. Interpret only calculated evidence.

Required CSV headers: `release_id,defect_count,release_date`. Dates use YYYY-MM-DD. Numeric values are bounded; no automatic correction or deletion. Run from repository root: `pip install -r agents/software-release-csv-numeric-summary/requirements.txt` and `streamlit run agents/software-release-csv-numeric-summary/app.py`. Local analysis requires no API key. Optional AI interpretation shares calculated results. Domain-configured variant of a shared deterministic engine; not autonomous. CI pending.

Awesome AI Agents • Curated by Rayees Yousuf.
