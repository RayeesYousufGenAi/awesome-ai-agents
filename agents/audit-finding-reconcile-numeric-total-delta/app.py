import sys
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parents[2]))
from agent_runtime.reconcile_ui import launch
SPEC = {"name":"Audit Finding Reconcile Numeric Total Delta","category":"Dataset reconciliation","mode":"numeric-total-delta","fields":["finding_id","status"],"task":"Reconcile two audit-finding datasets using finding_id and status. Compare numeric totals across both datasets. Interpret computed evidence only.","example":"finding_id,status\na,10\nb,20\n---\nfinding_id,status\na,12\nc,30"}
if __name__ == "__main__":
    launch(SPEC)
