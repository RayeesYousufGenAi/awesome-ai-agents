import sys
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parents[2]))
from agent_runtime.reconcile_ui import launch
SPEC = {"name":"Payment Reconcile Numeric Total Delta","category":"Dataset reconciliation","mode":"numeric-total-delta","fields":["payment_id","amount"],"task":"Reconcile two payment datasets using payment_id and amount. Compare numeric totals across both datasets. Interpret computed evidence only.","example":"payment_id,amount\na,10\nb,20\n---\npayment_id,amount\na,12\nc,30"}
if __name__ == "__main__":
    launch(SPEC)
