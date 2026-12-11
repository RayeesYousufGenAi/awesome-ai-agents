import sys
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parents[2]))
from agent_runtime.reconcile_ui import launch
SPEC = {"name":"Employee Equipment Reconcile Unchanged Values","category":"Dataset reconciliation","mode":"unchanged-values","fields":["asset_id","custodian"],"task":"Reconcile two employee-equipment datasets using asset_id and custodian. List matched identifiers with equal values. Interpret computed evidence only.","example":"asset_id,custodian\na,10\nb,20\n---\nasset_id,custodian\na,12\nc,30"}
if __name__ == "__main__":
    launch(SPEC)
