import sys
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parents[2]))
from agent_runtime.reconcile_ui import launch
SPEC = {"name":"Event Registration Reconcile Changed Values","category":"Dataset reconciliation","mode":"changed-values","fields":["registration_id","status"],"task":"Reconcile two event-registration datasets using registration_id and status. Report differing values for matched identifiers. Interpret computed evidence only.","example":"registration_id,status\na,10\nb,20\n---\nregistration_id,status\na,12\nc,30"}
if __name__ == "__main__":
    launch(SPEC)
