# Project Task Csv Monthly Totals

Analyze project-task CSV records with identifier task_id, numeric field effort_hours, and date field due_date. Aggregate numeric values by ISO calendar month. Interpret only calculated evidence.

Required CSV headers: `task_id,effort_hours,due_date`. Dates use YYYY-MM-DD. Numeric values are bounded; no automatic correction or deletion. Run from repository root: `pip install -r agents/project-task-csv-monthly-totals/requirements.txt` and `streamlit run agents/project-task-csv-monthly-totals/app.py`. Local analysis requires no API key. Optional AI interpretation shares calculated results. Domain-configured variant of a shared deterministic engine; not autonomous. CI pending.

Awesome AI Agents • Curated by Rayees Yousuf.
