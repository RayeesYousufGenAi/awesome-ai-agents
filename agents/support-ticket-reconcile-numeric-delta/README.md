# Support Ticket Reconcile Numeric Delta

Reconcile two support-ticket datasets using ticket_id and priority. Calculate right minus left for matched numeric values. Interpret computed evidence only.

Paste two CSV datasets separated by a line containing `---`. Required headers: `ticket_id,priority`. IDs must be unique per dataset. Numeric modes skip nonnumeric values and report omissions. Run from repository root: `pip install -r agents/support-ticket-reconcile-numeric-delta/requirements.txt` and `streamlit run agents/support-ticket-reconcile-numeric-delta/app.py`. Local processing needs no credentials. Optional AI interpretation shares computed results. Shared engine variant, not autonomous. CI pending.

Awesome AI Agents • Curated by Rayees Yousuf.
