import sys
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parents[2]))
from agent_runtime.reconcile_ui import launch
SPEC = {"name":"Supplier Reconcile Right Only","category":"Dataset reconciliation","mode":"right-only","fields":["supplier_id","status"],"task":"Reconcile two supplier datasets using supplier_id and status. List identifiers present only in the right dataset. Interpret computed evidence only.","example":"supplier_id,status\na,10\nb,20\n---\nsupplier_id,status\na,12\nc,30"}
if __name__ == "__main__":
    launch(SPEC)
