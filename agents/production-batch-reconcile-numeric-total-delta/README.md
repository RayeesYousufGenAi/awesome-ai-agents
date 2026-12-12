# Production Batch Reconcile Numeric Total Delta

Reconcile two production-batch datasets using batch_id and output. Compare numeric totals across both datasets. Interpret computed evidence only.

Paste two CSV datasets separated by a line containing `---`. Required headers: `batch_id,output`. IDs must be unique per dataset. Numeric modes skip nonnumeric values and report omissions. Run from repository root: `pip install -r agents/production-batch-reconcile-numeric-total-delta/requirements.txt` and `streamlit run agents/production-batch-reconcile-numeric-total-delta/app.py`. Local processing needs no credentials. Optional AI interpretation shares computed results. Shared engine variant, not autonomous. CI pending.

Awesome AI Agents • Curated by Rayees Yousuf.
