# Publication Reconcile Numeric Delta

Reconcile two publication datasets using article_id and revision. Calculate right minus left for matched numeric values. Interpret computed evidence only.

Paste two CSV datasets separated by a line containing `---`. Required headers: `article_id,revision`. IDs must be unique per dataset. Numeric modes skip nonnumeric values and report omissions. Run from repository root: `pip install -r agents/publication-reconcile-numeric-delta/requirements.txt` and `streamlit run agents/publication-reconcile-numeric-delta/app.py`. Local processing needs no credentials. Optional AI interpretation shares computed results. Shared engine variant, not autonomous. CI pending.

Awesome AI Agents • Curated by Rayees Yousuf.
