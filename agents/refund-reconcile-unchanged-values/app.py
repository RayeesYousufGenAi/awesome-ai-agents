import sys
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parents[2]))
from agent_runtime.reconcile_ui import launch
SPEC = {"name":"Refund Reconcile Unchanged Values","category":"Dataset reconciliation","mode":"unchanged-values","fields":["refund_id","amount"],"task":"Reconcile two refund datasets using refund_id and amount. List matched identifiers with equal values. Interpret computed evidence only.","example":"refund_id,amount\na,10\nb,20\n---\nrefund_id,amount\na,12\nc,30"}
if __name__ == "__main__":
    launch(SPEC)
