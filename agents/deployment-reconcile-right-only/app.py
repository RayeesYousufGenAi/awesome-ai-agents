import sys
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parents[2]))
from agent_runtime.reconcile_ui import launch
SPEC = {"name":"Deployment Reconcile Right Only","category":"Dataset reconciliation","mode":"right-only","fields":["deployment_id","version"],"task":"Reconcile two deployment datasets using deployment_id and version. List identifiers present only in the right dataset. Interpret computed evidence only.","example":"deployment_id,version\na,10\nb,20\n---\ndeployment_id,version\na,12\nc,30"}
if __name__ == "__main__":
    launch(SPEC)
