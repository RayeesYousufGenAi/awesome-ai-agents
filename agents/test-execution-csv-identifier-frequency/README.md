# Test Execution Csv Identifier Frequency

Analyze test-execution CSV records with identifier test_id, numeric field duration_seconds, and date field execution_date. Count records per identifier. Interpret only calculated evidence.

Required CSV headers: `test_id,duration_seconds,execution_date`. Dates use YYYY-MM-DD. Numeric values are bounded; no automatic correction or deletion. Run from repository root: `pip install -r agents/test-execution-csv-identifier-frequency/requirements.txt` and `streamlit run agents/test-execution-csv-identifier-frequency/app.py`. Local analysis requires no API key. Optional AI interpretation shares calculated results. Domain-configured variant of a shared deterministic engine; not autonomous. CI pending.

Awesome AI Agents • Curated by Rayees Yousuf.
