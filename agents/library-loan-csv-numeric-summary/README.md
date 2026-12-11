# Library Loan Csv Numeric Summary

Analyze library-loan CSV records with identifier loan_id, numeric field item_count, and date field return_date. Calculate count, sum, minimum, maximum and mean of numeric values. Interpret only calculated evidence.

Required CSV headers: `loan_id,item_count,return_date`. Dates use YYYY-MM-DD. Numeric values are bounded; no automatic correction or deletion. Run from repository root: `pip install -r agents/library-loan-csv-numeric-summary/requirements.txt` and `streamlit run agents/library-loan-csv-numeric-summary/app.py`. Local analysis requires no API key. Optional AI interpretation shares calculated results. Domain-configured variant of a shared deterministic engine; not autonomous. CI pending.

Awesome AI Agents • Curated by Rayees Yousuf.
