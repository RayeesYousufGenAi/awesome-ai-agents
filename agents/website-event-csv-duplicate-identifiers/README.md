# Website Event Csv Duplicate Identifiers

Analyze website-event CSV records with identifier event_id, numeric field event_count, and date field event_date. Count duplicate record identifiers. Interpret only calculated evidence.

Required CSV headers: `event_id,event_count,event_date`. Dates use YYYY-MM-DD. Numeric values are bounded; no automatic correction or deletion. Run from repository root: `pip install -r agents/website-event-csv-duplicate-identifiers/requirements.txt` and `streamlit run agents/website-event-csv-duplicate-identifiers/app.py`. Local analysis requires no API key. Optional AI interpretation shares calculated results. Domain-configured variant of a shared deterministic engine; not autonomous. CI pending.

Awesome AI Agents • Curated by Rayees Yousuf.
