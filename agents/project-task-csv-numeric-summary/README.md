# Project Task Csv Numeric Summary

Analyze project-task CSV records with identifier task_id, numeric field effort_hours, and date field due_date. Calculate count, sum, minimum, maximum and mean of numeric values. Interpret only calculated evidence.

Required CSV headers: `task_id,effort_hours,due_date`. Dates use YYYY-MM-DD. Numeric values are bounded; no automatic correction or deletion. Run from repository root: `pip install -r agents/project-task-csv-numeric-summary/requirements.txt` and `streamlit run agents/project-task-csv-numeric-summary/app.py`. Local analysis requires no API key. Optional AI interpretation shares calculated results. Domain-configured variant of a shared deterministic engine; not autonomous. CI pending.

Awesome AI Agents • Curated by Rayees Yousuf.
