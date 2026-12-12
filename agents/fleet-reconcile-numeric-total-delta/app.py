import sys
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parents[2]))
from agent_runtime.reconcile_ui import launch
SPEC = {"name":"Fleet Reconcile Numeric Total Delta","category":"Dataset reconciliation","mode":"numeric-total-delta","fields":["vehicle_id","mileage"],"task":"Reconcile two fleet datasets using vehicle_id and mileage. Compare numeric totals across both datasets. Interpret computed evidence only.","example":"vehicle_id,mileage\na,10\nb,20\n---\nvehicle_id,mileage\na,12\nc,30"}
if __name__ == "__main__":
    launch(SPEC)
