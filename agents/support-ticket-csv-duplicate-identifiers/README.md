# Support Ticket Csv Duplicate Identifiers

Analyze support-ticket CSV records with identifier ticket_id, numeric field handling_minutes, and date field created_date. Count duplicate record identifiers. Interpret only calculated evidence.

Required CSV headers: `ticket_id,handling_minutes,created_date`. Dates use YYYY-MM-DD. Numeric values are bounded; no automatic correction or deletion. Run from repository root: `pip install -r agents/support-ticket-csv-duplicate-identifiers/requirements.txt` and `streamlit run agents/support-ticket-csv-duplicate-identifiers/app.py`. Local analysis requires no API key. Optional AI interpretation shares calculated results. Domain-configured variant of a shared deterministic engine; not autonomous. CI pending.

Awesome AI Agents • Curated by Rayees Yousuf.
