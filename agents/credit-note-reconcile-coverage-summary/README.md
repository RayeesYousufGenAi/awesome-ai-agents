# Credit Note Reconcile Coverage Summary

Reconcile two credit-note datasets using note_id and amount. Report counts of matched and unmatched identifiers. Interpret computed evidence only.

Paste two CSV datasets separated by a line containing `---`. Required headers: `note_id,amount`. IDs must be unique per dataset. Numeric modes skip nonnumeric values and report omissions. Run from repository root: `pip install -r agents/credit-note-reconcile-coverage-summary/requirements.txt` and `streamlit run agents/credit-note-reconcile-coverage-summary/app.py`. Local processing needs no credentials. Optional AI interpretation shares computed results. Shared engine variant, not autonomous. CI pending.

Awesome AI Agents • Curated by Rayees Yousuf.
