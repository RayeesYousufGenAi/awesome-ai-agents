# Customer Reconcile Matched Ids

Reconcile two customer datasets using customer_id and status. List identifiers shared by both datasets. Interpret computed evidence only.

Paste two CSV datasets separated by a line containing `---`. Required headers: `customer_id,status`. IDs must be unique per dataset. Numeric modes skip nonnumeric values and report omissions. Run from repository root: `pip install -r agents/customer-reconcile-matched-ids/requirements.txt` and `streamlit run agents/customer-reconcile-matched-ids/app.py`. Local processing needs no credentials. Optional AI interpretation shares computed results. Shared engine variant, not autonomous. CI pending.

Awesome AI Agents • Curated by Rayees Yousuf.
