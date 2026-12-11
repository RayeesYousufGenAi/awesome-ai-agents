# Support Ticket Csv Date Range

Analyze support-ticket CSV records with identifier ticket_id, numeric field handling_minutes, and date field created_date. Report earliest and latest valid dates. Interpret only calculated evidence.

Required CSV headers: `ticket_id,handling_minutes,created_date`. Dates use YYYY-MM-DD. Numeric values are bounded; no automatic correction or deletion. Run from repository root: `pip install -r agents/support-ticket-csv-date-range/requirements.txt` and `streamlit run agents/support-ticket-csv-date-range/app.py`. Local analysis requires no API key. Optional AI interpretation shares calculated results. Domain-configured variant of a shared deterministic engine; not autonomous. CI pending.

Awesome AI Agents • Curated by Rayees Yousuf.
