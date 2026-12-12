# Expense Claim Csv Date Range

Analyze expense-claim CSV records with identifier claim_id, numeric field amount, and date field claim_date. Report earliest and latest valid dates. Interpret only calculated evidence.

Required CSV headers: `claim_id,amount,claim_date`. Dates use YYYY-MM-DD. Numeric values are bounded; no automatic correction or deletion. Run from repository root: `pip install -r agents/expense-claim-csv-date-range/requirements.txt` and `streamlit run agents/expense-claim-csv-date-range/app.py`. Local analysis requires no API key. Optional AI interpretation shares calculated results. Domain-configured variant of a shared deterministic engine; not autonomous. CI pending.

Awesome AI Agents • Curated by Rayees Yousuf.
