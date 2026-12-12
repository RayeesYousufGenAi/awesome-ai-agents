import sys
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parents[2]))
from agent_runtime.reconcile_ui import launch
SPEC = {"name":"Advertising Click Reconcile Coverage Summary","category":"Dataset reconciliation","mode":"coverage-summary","fields":["event_id","count"],"task":"Reconcile two advertising-click datasets using event_id and count. Report counts of matched and unmatched identifiers. Interpret computed evidence only.","example":"event_id,count\na,10\nb,20\n---\nevent_id,count\na,12\nc,30"}
if __name__ == "__main__":
    launch(SPEC)
