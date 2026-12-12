# Advertising Click Reconcile Coverage Summary

Reconcile two advertising-click datasets using event_id and count. Report counts of matched and unmatched identifiers. Interpret computed evidence only.

Paste two CSV datasets separated by a line containing `---`. Required headers: `event_id,count`. IDs must be unique per dataset. Numeric modes skip nonnumeric values and report omissions. Run from repository root: `pip install -r agents/advertising-click-reconcile-coverage-summary/requirements.txt` and `streamlit run agents/advertising-click-reconcile-coverage-summary/app.py`. Local processing needs no credentials. Optional AI interpretation shares computed results. Shared engine variant, not autonomous. CI pending.

Awesome AI Agents • Curated by Rayees Yousuf.
