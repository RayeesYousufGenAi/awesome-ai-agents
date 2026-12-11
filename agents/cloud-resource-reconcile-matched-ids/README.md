# Cloud Resource Reconcile Matched Ids

Reconcile two cloud-resource datasets using resource_id and cost. List identifiers shared by both datasets. Interpret computed evidence only.

Paste two CSV datasets separated by a line containing `---`. Required headers: `resource_id,cost`. IDs must be unique per dataset. Numeric modes skip nonnumeric values and report omissions. Run from repository root: `pip install -r agents/cloud-resource-reconcile-matched-ids/requirements.txt` and `streamlit run agents/cloud-resource-reconcile-matched-ids/app.py`. Local processing needs no credentials. Optional AI interpretation shares computed results. Shared engine variant, not autonomous. CI pending.

Awesome AI Agents • Curated by Rayees Yousuf.
