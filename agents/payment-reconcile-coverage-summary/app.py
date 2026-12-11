import sys
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parents[2]))
from agent_runtime.reconcile_ui import launch
SPEC = {"name":"Payment Reconcile Coverage Summary","category":"Dataset reconciliation","mode":"coverage-summary","fields":["payment_id","amount"],"task":"Reconcile two payment datasets using payment_id and amount. Report counts of matched and unmatched identifiers. Interpret computed evidence only.","example":"payment_id,amount\na,10\nb,20\n---\npayment_id,amount\na,12\nc,30"}
if __name__ == "__main__":
    launch(SPEC)
