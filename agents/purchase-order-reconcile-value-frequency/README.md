# Purchase Order Reconcile Value Frequency

Reconcile two purchase-order datasets using po_id and quantity. Compare value frequency distributions. Interpret computed evidence only.

Paste two CSV datasets separated by a line containing `---`. Required headers: `po_id,quantity`. IDs must be unique per dataset. Numeric modes skip nonnumeric values and report omissions. Run from repository root: `pip install -r agents/purchase-order-reconcile-value-frequency/requirements.txt` and `streamlit run agents/purchase-order-reconcile-value-frequency/app.py`. Local processing needs no credentials. Optional AI interpretation shares computed results. Shared engine variant, not autonomous. CI pending.

Awesome AI Agents • Curated by Rayees Yousuf.
