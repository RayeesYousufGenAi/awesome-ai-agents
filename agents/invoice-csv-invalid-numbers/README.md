# Invoice Csv Invalid Numbers

Analyze invoice CSV records with identifier invoice_id, numeric field amount, and date field due_date. Identify rows with invalid or nonfinite numeric values. Interpret only calculated evidence.

Required CSV headers: `invoice_id,amount,due_date`. Dates use YYYY-MM-DD. Numeric values are bounded; no automatic correction or deletion. Run from repository root: `pip install -r agents/invoice-csv-invalid-numbers/requirements.txt` and `streamlit run agents/invoice-csv-invalid-numbers/app.py`. Local analysis requires no API key. Optional AI interpretation shares calculated results. Domain-configured variant of a shared deterministic engine; not autonomous. CI pending.

Awesome AI Agents • Curated by Rayees Yousuf.
