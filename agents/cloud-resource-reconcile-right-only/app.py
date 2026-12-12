import sys
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parents[2]))
from agent_runtime.reconcile_ui import launch
SPEC = {"name":"Cloud Resource Reconcile Right Only","category":"Dataset reconciliation","mode":"right-only","fields":["resource_id","cost"],"task":"Reconcile two cloud-resource datasets using resource_id and cost. List identifiers present only in the right dataset. Interpret computed evidence only.","example":"resource_id,cost\na,10\nb,20\n---\nresource_id,cost\na,12\nc,30"}
if __name__ == "__main__":
    launch(SPEC)
