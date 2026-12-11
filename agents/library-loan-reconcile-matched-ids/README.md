# Library Loan Reconcile Matched Ids

Reconcile two library-loan datasets using loan_id and due_date. List identifiers shared by both datasets. Interpret computed evidence only.

Paste two CSV datasets separated by a line containing `---`. Required headers: `loan_id,due_date`. IDs must be unique per dataset. Numeric modes skip nonnumeric values and report omissions. Run from repository root: `pip install -r agents/library-loan-reconcile-matched-ids/requirements.txt` and `streamlit run agents/library-loan-reconcile-matched-ids/app.py`. Local processing needs no credentials. Optional AI interpretation shares computed results. Shared engine variant, not autonomous. CI pending.

Awesome AI Agents • Curated by Rayees Yousuf.
