import sys
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parents[2]))
from agent_runtime.reconcile_ui import launch
SPEC = {"name":"Cloud Resource Reconcile Changed Values","category":"Dataset reconciliation","mode":"changed-values","fields":["resource_id","cost"],"task":"Reconcile two cloud-resource datasets using resource_id and cost. Report differing values for matched identifiers. Interpret computed evidence only.","example":"resource_id,cost\na,10\nb,20\n---\nresource_id,cost\na,12\nc,30"}
if __name__ == "__main__":
    launch(SPEC)
