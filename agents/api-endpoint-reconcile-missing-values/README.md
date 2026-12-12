# Api Endpoint Reconcile Missing Values

Reconcile two api-endpoint datasets using endpoint_id and path. Report blank values on either side. Interpret computed evidence only.

Paste two CSV datasets separated by a line containing `---`. Required headers: `endpoint_id,path`. IDs must be unique per dataset. Numeric modes skip nonnumeric values and report omissions. Run from repository root: `pip install -r agents/api-endpoint-reconcile-missing-values/requirements.txt` and `streamlit run agents/api-endpoint-reconcile-missing-values/app.py`. Local processing needs no credentials. Optional AI interpretation shares computed results. Shared engine variant, not autonomous. CI pending.

Awesome AI Agents • Curated by Rayees Yousuf.
