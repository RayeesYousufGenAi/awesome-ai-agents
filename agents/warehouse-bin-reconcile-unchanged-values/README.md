# Warehouse Bin Reconcile Unchanged Values

Reconcile two warehouse-bin datasets using bin_id and capacity. List matched identifiers with equal values. Interpret computed evidence only.

Paste two CSV datasets separated by a line containing `---`. Required headers: `bin_id,capacity`. IDs must be unique per dataset. Numeric modes skip nonnumeric values and report omissions. Run from repository root: `pip install -r agents/warehouse-bin-reconcile-unchanged-values/requirements.txt` and `streamlit run agents/warehouse-bin-reconcile-unchanged-values/app.py`. Local processing needs no credentials. Optional AI interpretation shares computed results. Shared engine variant, not autonomous. CI pending.

Awesome AI Agents • Curated by Rayees Yousuf.
