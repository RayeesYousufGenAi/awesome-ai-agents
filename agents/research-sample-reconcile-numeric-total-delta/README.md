# Research Sample Reconcile Numeric Total Delta

Reconcile two research-sample datasets using sample_id and measurement. Compare numeric totals across both datasets. Interpret computed evidence only.

Paste two CSV datasets separated by a line containing `---`. Required headers: `sample_id,measurement`. IDs must be unique per dataset. Numeric modes skip nonnumeric values and report omissions. Run from repository root: `pip install -r agents/research-sample-reconcile-numeric-total-delta/requirements.txt` and `streamlit run agents/research-sample-reconcile-numeric-total-delta/app.py`. Local processing needs no credentials. Optional AI interpretation shares computed results. Shared engine variant, not autonomous. CI pending.

Awesome AI Agents • Curated by Rayees Yousuf.
