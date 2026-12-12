# Employee Equipment Reconcile Coverage Summary

Reconcile two employee-equipment datasets using asset_id and custodian. Report counts of matched and unmatched identifiers. Interpret computed evidence only.

Paste two CSV datasets separated by a line containing `---`. Required headers: `asset_id,custodian`. IDs must be unique per dataset. Numeric modes skip nonnumeric values and report omissions. Run from repository root: `pip install -r agents/employee-equipment-reconcile-coverage-summary/requirements.txt` and `streamlit run agents/employee-equipment-reconcile-coverage-summary/app.py`. Local processing needs no credentials. Optional AI interpretation shares computed results. Shared engine variant, not autonomous. CI pending.

Awesome AI Agents • Curated by Rayees Yousuf.
