import sys
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parents[2]))
from agent_runtime.reconcile_ui import launch
SPEC = {"name":"Access Request Reconcile Coverage Summary","category":"Dataset reconciliation","mode":"coverage-summary","fields":["request_id","permission"],"task":"Reconcile two access-request datasets using request_id and permission. Report counts of matched and unmatched identifiers. Interpret computed evidence only.","example":"request_id,permission\na,10\nb,20\n---\nrequest_id,permission\na,12\nc,30"}
if __name__ == "__main__":
    launch(SPEC)
