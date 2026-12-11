import sys
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parents[2]))
from agent_runtime.reconcile_ui import launch
SPEC = {"name":"Incident Reconcile Missing Values","category":"Dataset reconciliation","mode":"missing-values","fields":["incident_id","severity"],"task":"Reconcile two incident datasets using incident_id and severity. Report blank values on either side. Interpret computed evidence only.","example":"incident_id,severity\na,10\nb,20\n---\nincident_id,severity\na,12\nc,30"}
if __name__ == "__main__":
    launch(SPEC)
