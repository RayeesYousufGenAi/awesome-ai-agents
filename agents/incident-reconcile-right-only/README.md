# Incident Reconcile Right Only

Reconcile two incident datasets using incident_id and severity. List identifiers present only in the right dataset. Interpret computed evidence only.

Paste two CSV datasets separated by a line containing `---`. Required headers: `incident_id,severity`. IDs must be unique per dataset. Numeric modes skip nonnumeric values and report omissions. Run from repository root: `pip install -r agents/incident-reconcile-right-only/requirements.txt` and `streamlit run agents/incident-reconcile-right-only/app.py`. Local processing needs no credentials. Optional AI interpretation shares computed results. Shared engine variant, not autonomous. CI pending.

Awesome AI Agents • Curated by Rayees Yousuf.
