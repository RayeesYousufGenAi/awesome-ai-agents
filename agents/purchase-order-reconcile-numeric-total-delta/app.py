import sys
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parents[2]))
from agent_runtime.reconcile_ui import launch
SPEC = {"name":"Purchase Order Reconcile Numeric Total Delta","category":"Dataset reconciliation","mode":"numeric-total-delta","fields":["po_id","quantity"],"task":"Reconcile two purchase-order datasets using po_id and quantity. Compare numeric totals across both datasets. Interpret computed evidence only.","example":"po_id,quantity\na,10\nb,20\n---\npo_id,quantity\na,12\nc,30"}
if __name__ == "__main__":
    launch(SPEC)
