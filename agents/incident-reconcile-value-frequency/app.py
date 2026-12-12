import sys
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parents[2]))
from agent_runtime.reconcile_ui import launch
SPEC = {"name":"Incident Reconcile Value Frequency","category":"Dataset reconciliation","mode":"value-frequency","fields":["incident_id","severity"],"task":"Reconcile two incident datasets using incident_id and severity. Compare value frequency distributions. Interpret computed evidence only.","example":"incident_id,severity\na,10\nb,20\n---\nincident_id,severity\na,12\nc,30"}
if __name__ == "__main__":
    launch(SPEC)
