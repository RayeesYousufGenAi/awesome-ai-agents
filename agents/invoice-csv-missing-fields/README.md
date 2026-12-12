# Invoice Csv Missing Fields

Analyze invoice CSV records with identifier invoice_id, numeric field amount, and date field due_date. Report missing values in required columns. Interpret only calculated evidence.

Required CSV headers: `invoice_id,amount,due_date`. Dates use YYYY-MM-DD. Numeric values are bounded; no automatic correction or deletion. Run from repository root: `pip install -r agents/invoice-csv-missing-fields/requirements.txt` and `streamlit run agents/invoice-csv-missing-fields/app.py`. Local analysis requires no API key. Optional AI interpretation shares calculated results. Domain-configured variant of a shared deterministic engine; not autonomous. CI pending.

Awesome AI Agents • Curated by Rayees Yousuf.
