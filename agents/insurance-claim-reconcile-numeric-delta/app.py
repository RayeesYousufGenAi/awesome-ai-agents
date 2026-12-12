import sys
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parents[2]))
from agent_runtime.reconcile_ui import launch
SPEC = {"name":"Insurance Claim Reconcile Numeric Delta","category":"Dataset reconciliation","mode":"numeric-delta","fields":["claim_id","amount"],"task":"Reconcile two insurance-claim datasets using claim_id and amount. Calculate right minus left for matched numeric values. Interpret computed evidence only.","example":"claim_id,amount\na,10\nb,20\n---\nclaim_id,amount\na,12\nc,30"}
if __name__ == "__main__":
    launch(SPEC)
