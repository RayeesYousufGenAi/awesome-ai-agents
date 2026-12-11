# Property Lease Reconcile Value Frequency

Reconcile two property-lease datasets using lease_id and rent. Compare value frequency distributions. Interpret computed evidence only.

Paste two CSV datasets separated by a line containing `---`. Required headers: `lease_id,rent`. IDs must be unique per dataset. Numeric modes skip nonnumeric values and report omissions. Run from repository root: `pip install -r agents/property-lease-reconcile-value-frequency/requirements.txt` and `streamlit run agents/property-lease-reconcile-value-frequency/app.py`. Local processing needs no credentials. Optional AI interpretation shares computed results. Shared engine variant, not autonomous. CI pending.

Awesome AI Agents • Curated by Rayees Yousuf.
