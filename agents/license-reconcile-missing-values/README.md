# License Reconcile Missing Values

Reconcile two license datasets using license_id and seats. Report blank values on either side. Interpret computed evidence only.

Paste two CSV datasets separated by a line containing `---`. Required headers: `license_id,seats`. IDs must be unique per dataset. Numeric modes skip nonnumeric values and report omissions. Run from repository root: `pip install -r agents/license-reconcile-missing-values/requirements.txt` and `streamlit run agents/license-reconcile-missing-values/app.py`. Local processing needs no credentials. Optional AI interpretation shares computed results. Shared engine variant, not autonomous. CI pending.

Awesome AI Agents • Curated by Rayees Yousuf.
