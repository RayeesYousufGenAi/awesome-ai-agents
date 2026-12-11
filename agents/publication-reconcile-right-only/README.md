# Publication Reconcile Right Only

Reconcile two publication datasets using article_id and revision. List identifiers present only in the right dataset. Interpret computed evidence only.

Paste two CSV datasets separated by a line containing `---`. Required headers: `article_id,revision`. IDs must be unique per dataset. Numeric modes skip nonnumeric values and report omissions. Run from repository root: `pip install -r agents/publication-reconcile-right-only/requirements.txt` and `streamlit run agents/publication-reconcile-right-only/app.py`. Local processing needs no credentials. Optional AI interpretation shares computed results. Shared engine variant, not autonomous. CI pending.

Awesome AI Agents • Curated by Rayees Yousuf.
