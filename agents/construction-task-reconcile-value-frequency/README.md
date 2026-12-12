# Construction Task Reconcile Value Frequency

Reconcile two construction-task datasets using task_id and progress. Compare value frequency distributions. Interpret computed evidence only.

Paste two CSV datasets separated by a line containing `---`. Required headers: `task_id,progress`. IDs must be unique per dataset. Numeric modes skip nonnumeric values and report omissions. Run from repository root: `pip install -r agents/construction-task-reconcile-value-frequency/requirements.txt` and `streamlit run agents/construction-task-reconcile-value-frequency/app.py`. Local processing needs no credentials. Optional AI interpretation shares computed results. Shared engine variant, not autonomous. CI pending.

Awesome AI Agents • Curated by Rayees Yousuf.
