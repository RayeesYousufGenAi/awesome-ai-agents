# Employee Equipment Reconcile Right Only

Reconcile two employee-equipment datasets using asset_id and custodian. List identifiers present only in the right dataset. Interpret computed evidence only.

Paste two CSV datasets separated by a line containing `---`. Required headers: `asset_id,custodian`. IDs must be unique per dataset. Numeric modes skip nonnumeric values and report omissions. Run from repository root: `pip install -r agents/employee-equipment-reconcile-right-only/requirements.txt` and `streamlit run agents/employee-equipment-reconcile-right-only/app.py`. Local processing needs no credentials. Optional AI interpretation shares computed results. Shared engine variant, not autonomous. CI pending.

Awesome AI Agents • Curated by Rayees Yousuf.
