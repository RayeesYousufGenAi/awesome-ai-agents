# Api Endpoint Reconcile Numeric Total Delta

Reconcile two api-endpoint datasets using endpoint_id and path. Compare numeric totals across both datasets. Interpret computed evidence only.

Paste two CSV datasets separated by a line containing `---`. Required headers: `endpoint_id,path`. IDs must be unique per dataset. Numeric modes skip nonnumeric values and report omissions. Run from repository root: `pip install -r agents/api-endpoint-reconcile-numeric-total-delta/requirements.txt` and `streamlit run agents/api-endpoint-reconcile-numeric-total-delta/app.py`. Local processing needs no credentials. Optional AI interpretation shares computed results. Shared engine variant, not autonomous. CI pending.

Awesome AI Agents • Curated by Rayees Yousuf.
