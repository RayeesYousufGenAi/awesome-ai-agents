# Event Registration Reconcile Numeric Delta

Reconcile two event-registration datasets using registration_id and status. Calculate right minus left for matched numeric values. Interpret computed evidence only.

Paste two CSV datasets separated by a line containing `---`. Required headers: `registration_id,status`. IDs must be unique per dataset. Numeric modes skip nonnumeric values and report omissions. Run from repository root: `pip install -r agents/event-registration-reconcile-numeric-delta/requirements.txt` and `streamlit run agents/event-registration-reconcile-numeric-delta/app.py`. Local processing needs no credentials. Optional AI interpretation shares computed results. Shared engine variant, not autonomous. CI pending.

Awesome AI Agents • Curated by Rayees Yousuf.
