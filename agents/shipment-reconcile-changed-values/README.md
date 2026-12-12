# Shipment Reconcile Changed Values

Reconcile two shipment datasets using shipment_id and weight. Report differing values for matched identifiers. Interpret computed evidence only.

Paste two CSV datasets separated by a line containing `---`. Required headers: `shipment_id,weight`. IDs must be unique per dataset. Numeric modes skip nonnumeric values and report omissions. Run from repository root: `pip install -r agents/shipment-reconcile-changed-values/requirements.txt` and `streamlit run agents/shipment-reconcile-changed-values/app.py`. Local processing needs no credentials. Optional AI interpretation shares computed results. Shared engine variant, not autonomous. CI pending.

Awesome AI Agents • Curated by Rayees Yousuf.
