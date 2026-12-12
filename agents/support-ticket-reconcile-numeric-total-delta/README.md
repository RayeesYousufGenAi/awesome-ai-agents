# Support Ticket Reconcile Numeric Total Delta

Reconcile two support-ticket datasets using ticket_id and priority. Compare numeric totals across both datasets. Interpret computed evidence only.

Paste two CSV datasets separated by a line containing `---`. Required headers: `ticket_id,priority`. IDs must be unique per dataset. Numeric modes skip nonnumeric values and report omissions. Run from repository root: `pip install -r agents/support-ticket-reconcile-numeric-total-delta/requirements.txt` and `streamlit run agents/support-ticket-reconcile-numeric-total-delta/app.py`. Local processing needs no credentials. Optional AI interpretation shares computed results. Shared engine variant, not autonomous. CI pending.

Awesome AI Agents • Curated by Rayees Yousuf.
