import sys
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parents[2]))
from agent_runtime.reconcile_ui import launch
SPEC = {"name":"Audit Finding Reconcile Left Only","category":"Dataset reconciliation","mode":"left-only","fields":["finding_id","status"],"task":"Reconcile two audit-finding datasets using finding_id and status. List identifiers present only in the left dataset. Interpret computed evidence only.","example":"finding_id,status\na,10\nb,20\n---\nfinding_id,status\na,12\nc,30"}
if __name__ == "__main__":
    launch(SPEC)
