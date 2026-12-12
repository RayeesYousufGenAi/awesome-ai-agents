# Product Reconcile Left Only

Reconcile two product datasets using sku and price. List identifiers present only in the left dataset. Interpret computed evidence only.

Paste two CSV datasets separated by a line containing `---`. Required headers: `sku,price`. IDs must be unique per dataset. Numeric modes skip nonnumeric values and report omissions. Run from repository root: `pip install -r agents/product-reconcile-left-only/requirements.txt` and `streamlit run agents/product-reconcile-left-only/app.py`. Local processing needs no credentials. Optional AI interpretation shares computed results. Shared engine variant, not autonomous. CI pending.

Awesome AI Agents • Curated by Rayees Yousuf.
