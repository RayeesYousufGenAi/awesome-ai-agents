import sys
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parents[2]))
from agent_runtime.reconcile_ui import launch
SPEC = {"name":"License Reconcile Matched Ids","category":"Dataset reconciliation","mode":"matched-ids","fields":["license_id","seats"],"task":"Reconcile two license datasets using license_id and seats. List identifiers shared by both datasets. Interpret computed evidence only.","example":"license_id,seats\na,10\nb,20\n---\nlicense_id,seats\na,12\nc,30"}
if __name__ == "__main__":
    launch(SPEC)
