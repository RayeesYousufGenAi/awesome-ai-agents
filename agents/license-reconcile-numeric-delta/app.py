import sys
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parents[2]))
from agent_runtime.reconcile_ui import launch
SPEC = {"name":"License Reconcile Numeric Delta","category":"Dataset reconciliation","mode":"numeric-delta","fields":["license_id","seats"],"task":"Reconcile two license datasets using license_id and seats. Calculate right minus left for matched numeric values. Interpret computed evidence only.","example":"license_id,seats\na,10\nb,20\n---\nlicense_id,seats\na,12\nc,30"}
if __name__ == "__main__":
    launch(SPEC)
