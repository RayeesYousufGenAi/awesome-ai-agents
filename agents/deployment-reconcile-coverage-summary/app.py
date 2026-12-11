import sys
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parents[2]))
from agent_runtime.reconcile_ui import launch
SPEC = {"name":"Deployment Reconcile Coverage Summary","category":"Dataset reconciliation","mode":"coverage-summary","fields":["deployment_id","version"],"task":"Reconcile two deployment datasets using deployment_id and version. Report counts of matched and unmatched identifiers. Interpret computed evidence only.","example":"deployment_id,version\na,10\nb,20\n---\ndeployment_id,version\na,12\nc,30"}
if __name__ == "__main__":
    launch(SPEC)
