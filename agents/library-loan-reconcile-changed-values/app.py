import sys
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parents[2]))
from agent_runtime.reconcile_ui import launch
SPEC = {"name":"Library Loan Reconcile Changed Values","category":"Dataset reconciliation","mode":"changed-values","fields":["loan_id","due_date"],"task":"Reconcile two library-loan datasets using loan_id and due_date. Report differing values for matched identifiers. Interpret computed evidence only.","example":"loan_id,due_date\na,10\nb,20\n---\nloan_id,due_date\na,12\nc,30"}
if __name__ == "__main__":
    launch(SPEC)
