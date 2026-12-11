import sys
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parents[2]))
from agent_runtime.reconcile_ui import launch
SPEC = {"name":"Maintenance Reconcile Right Only","category":"Dataset reconciliation","mode":"right-only","fields":["work_order_id","status"],"task":"Reconcile two maintenance datasets using work_order_id and status. List identifiers present only in the right dataset. Interpret computed evidence only.","example":"work_order_id,status\na,10\nb,20\n---\nwork_order_id,status\na,12\nc,30"}
if __name__ == "__main__":
    launch(SPEC)
