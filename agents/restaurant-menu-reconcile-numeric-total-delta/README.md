# Restaurant Menu Reconcile Numeric Total Delta

Reconcile two restaurant-menu datasets using item_id and price. Compare numeric totals across both datasets. Interpret computed evidence only.

Paste two CSV datasets separated by a line containing `---`. Required headers: `item_id,price`. IDs must be unique per dataset. Numeric modes skip nonnumeric values and report omissions. Run from repository root: `pip install -r agents/restaurant-menu-reconcile-numeric-total-delta/requirements.txt` and `streamlit run agents/restaurant-menu-reconcile-numeric-total-delta/app.py`. Local processing needs no credentials. Optional AI interpretation shares computed results. Shared engine variant, not autonomous. CI pending.

Awesome AI Agents • Curated by Rayees Yousuf.
