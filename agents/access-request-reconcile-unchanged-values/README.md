# Access Request Reconcile Unchanged Values

Reconcile two access-request datasets using request_id and permission. List matched identifiers with equal values. Interpret computed evidence only.

Paste two CSV datasets separated by a line containing `---`. Required headers: `request_id,permission`. IDs must be unique per dataset. Numeric modes skip nonnumeric values and report omissions. Run from repository root: `pip install -r agents/access-request-reconcile-unchanged-values/requirements.txt` and `streamlit run agents/access-request-reconcile-unchanged-values/app.py`. Local processing needs no credentials. Optional AI interpretation shares computed results. Shared engine variant, not autonomous. CI pending.

Awesome AI Agents • Curated by Rayees Yousuf.
