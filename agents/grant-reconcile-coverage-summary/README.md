# Grant Reconcile Coverage Summary

Reconcile two grant datasets using grant_id and amount. Report counts of matched and unmatched identifiers. Interpret computed evidence only.

Paste two CSV datasets separated by a line containing `---`. Required headers: `grant_id,amount`. IDs must be unique per dataset. Numeric modes skip nonnumeric values and report omissions. Run from repository root: `pip install -r agents/grant-reconcile-coverage-summary/requirements.txt` and `streamlit run agents/grant-reconcile-coverage-summary/app.py`. Local processing needs no credentials. Optional AI interpretation shares computed results. Shared engine variant, not autonomous. CI pending.

Awesome AI Agents • Curated by Rayees Yousuf.
