# Course Enrollment Reconcile Value Frequency

Reconcile two course-enrollment datasets using enrollment_id and status. Compare value frequency distributions. Interpret computed evidence only.

Paste two CSV datasets separated by a line containing `---`. Required headers: `enrollment_id,status`. IDs must be unique per dataset. Numeric modes skip nonnumeric values and report omissions. Run from repository root: `pip install -r agents/course-enrollment-reconcile-value-frequency/requirements.txt` and `streamlit run agents/course-enrollment-reconcile-value-frequency/app.py`. Local processing needs no credentials. Optional AI interpretation shares computed results. Shared engine variant, not autonomous. CI pending.

Awesome AI Agents • Curated by Rayees Yousuf.
