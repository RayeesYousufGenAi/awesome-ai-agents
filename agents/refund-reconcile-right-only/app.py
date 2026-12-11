import sys
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parents[2]))
from agent_runtime.reconcile_ui import launch
SPEC = {"name":"Refund Reconcile Right Only","category":"Dataset reconciliation","mode":"right-only","fields":["refund_id","amount"],"task":"Reconcile two refund datasets using refund_id and amount. List identifiers present only in the right dataset. Interpret computed evidence only.","example":"refund_id,amount\na,10\nb,20\n---\nrefund_id,amount\na,12\nc,30"}
if __name__ == "__main__":
    launch(SPEC)
