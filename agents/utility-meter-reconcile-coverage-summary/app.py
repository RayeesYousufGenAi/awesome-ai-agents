import sys
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parents[2]))
from agent_runtime.reconcile_ui import launch
SPEC = {"name":"Utility Meter Reconcile Coverage Summary","category":"Dataset reconciliation","mode":"coverage-summary","fields":["meter_id","reading"],"task":"Reconcile two utility-meter datasets using meter_id and reading. Report counts of matched and unmatched identifiers. Interpret computed evidence only.","example":"meter_id,reading\na,10\nb,20\n---\nmeter_id,reading\na,12\nc,30"}
if __name__ == "__main__":
    launch(SPEC)
