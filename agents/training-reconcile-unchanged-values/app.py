import sys
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parents[2]))
from agent_runtime.reconcile_ui import launch
SPEC = {"name":"Training Reconcile Unchanged Values","category":"Dataset reconciliation","mode":"unchanged-values","fields":["session_id","attendance"],"task":"Reconcile two training datasets using session_id and attendance. List matched identifiers with equal values. Interpret computed evidence only.","example":"session_id,attendance\na,10\nb,20\n---\nsession_id,attendance\na,12\nc,30"}
if __name__ == "__main__":
    launch(SPEC)
