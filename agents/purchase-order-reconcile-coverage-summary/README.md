# Purchase Order Reconcile Coverage Summary

Reconcile two purchase-order datasets using po_id and quantity. Report counts of matched and unmatched identifiers. Interpret computed evidence only.

Paste two CSV datasets separated by a line containing `---`. Required headers: `po_id,quantity`. IDs must be unique per dataset. Numeric modes skip nonnumeric values and report omissions. Run from repository root: `pip install -r agents/purchase-order-reconcile-coverage-summary/requirements.txt` and `streamlit run agents/purchase-order-reconcile-coverage-summary/app.py`. Local processing needs no credentials. Optional AI interpretation shares computed results. Shared engine variant, not autonomous. CI pending.

Awesome AI Agents • Curated by Rayees Yousuf.
