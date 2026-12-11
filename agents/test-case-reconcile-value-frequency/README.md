# Test Case Reconcile Value Frequency

Reconcile two test-case datasets using test_id and result. Compare value frequency distributions. Interpret computed evidence only.

Paste two CSV datasets separated by a line containing `---`. Required headers: `test_id,result`. IDs must be unique per dataset. Numeric modes skip nonnumeric values and report omissions. Run from repository root: `pip install -r agents/test-case-reconcile-value-frequency/requirements.txt` and `streamlit run agents/test-case-reconcile-value-frequency/app.py`. Local processing needs no credentials. Optional AI interpretation shares computed results. Shared engine variant, not autonomous. CI pending.

Awesome AI Agents • Curated by Rayees Yousuf.
