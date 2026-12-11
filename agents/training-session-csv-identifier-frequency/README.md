# Training Session Csv Identifier Frequency

Analyze training-session CSV records with identifier session_id, numeric field attendance, and date field session_date. Count records per identifier. Interpret only calculated evidence.

Required CSV headers: `session_id,attendance,session_date`. Dates use YYYY-MM-DD. Numeric values are bounded; no automatic correction or deletion. Run from repository root: `pip install -r agents/training-session-csv-identifier-frequency/requirements.txt` and `streamlit run agents/training-session-csv-identifier-frequency/app.py`. Local analysis requires no API key. Optional AI interpretation shares calculated results. Domain-configured variant of a shared deterministic engine; not autonomous. CI pending.

Awesome AI Agents • Curated by Rayees Yousuf.
