# Expense Claim Csv Invalid Numbers

Analyze expense-claim CSV records with identifier claim_id, numeric field amount, and date field claim_date. Identify rows with invalid or nonfinite numeric values. Interpret only calculated evidence.

Required CSV headers: `claim_id,amount,claim_date`. Dates use YYYY-MM-DD. Numeric values are bounded; no automatic correction or deletion. Run from repository root: `pip install -r agents/expense-claim-csv-invalid-numbers/requirements.txt` and `streamlit run agents/expense-claim-csv-invalid-numbers/app.py`. Local analysis requires no API key. Optional AI interpretation shares calculated results. Domain-configured variant of a shared deterministic engine; not autonomous. CI pending.

Awesome AI Agents • Curated by Rayees Yousuf.
