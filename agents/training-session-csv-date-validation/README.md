# Training Session Csv Date Validation

Analyze training-session CSV records with identifier session_id, numeric field attendance, and date field session_date. Identify rows with invalid ISO calendar dates. Interpret only calculated evidence.

Required CSV headers: `session_id,attendance,session_date`. Dates use YYYY-MM-DD. Numeric values are bounded; no automatic correction or deletion. Run from repository root: `pip install -r agents/training-session-csv-date-validation/requirements.txt` and `streamlit run agents/training-session-csv-date-validation/app.py`. Local analysis requires no API key. Optional AI interpretation shares calculated results. Domain-configured variant of a shared deterministic engine; not autonomous. CI pending.

Awesome AI Agents • Curated by Rayees Yousuf.
