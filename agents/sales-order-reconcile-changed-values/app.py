import sys
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parents[2]))
from agent_runtime.reconcile_ui import launch
SPEC = {"name":"Sales Order Reconcile Changed Values","category":"Dataset reconciliation","mode":"changed-values","fields":["order_id","total"],"task":"Reconcile two sales-order datasets using order_id and total. Report differing values for matched identifiers. Interpret computed evidence only.","example":"order_id,total\na,10\nb,20\n---\norder_id,total\na,12\nc,30"}
if __name__ == "__main__":
    launch(SPEC)
