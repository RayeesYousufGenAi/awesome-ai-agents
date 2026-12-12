# Utility Meter Reconcile Numeric Total Delta

Reconcile two utility-meter datasets using meter_id and reading. Compare numeric totals across both datasets. Interpret computed evidence only.

Paste two CSV datasets separated by a line containing `---`. Required headers: `meter_id,reading`. IDs must be unique per dataset. Numeric modes skip nonnumeric values and report omissions. Run from repository root: `pip install -r agents/utility-meter-reconcile-numeric-total-delta/requirements.txt` and `streamlit run agents/utility-meter-reconcile-numeric-total-delta/app.py`. Local processing needs no credentials. Optional AI interpretation shares computed results. Shared engine variant, not autonomous. CI pending.

Awesome AI Agents • Curated by Rayees Yousuf.
