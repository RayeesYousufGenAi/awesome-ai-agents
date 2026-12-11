# Fuel Reconcile Missing Values

Reconcile two fuel datasets using receipt_id and volume. Report blank values on either side. Interpret computed evidence only.

Paste two CSV datasets separated by a line containing `---`. Required headers: `receipt_id,volume`. IDs must be unique per dataset. Numeric modes skip nonnumeric values and report omissions. Run from repository root: `pip install -r agents/fuel-reconcile-missing-values/requirements.txt` and `streamlit run agents/fuel-reconcile-missing-values/app.py`. Local processing needs no credentials. Optional AI interpretation shares computed results. Shared engine variant, not autonomous. CI pending.

Awesome AI Agents • Curated by Rayees Yousuf.
