import sys
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parents[2]))
from agent_runtime.reconcile_ui import launch
SPEC = {"name":"Shipment Reconcile Numeric Delta","category":"Dataset reconciliation","mode":"numeric-delta","fields":["shipment_id","weight"],"task":"Reconcile two shipment datasets using shipment_id and weight. Calculate right minus left for matched numeric values. Interpret computed evidence only.","example":"shipment_id,weight\na,10\nb,20\n---\nshipment_id,weight\na,12\nc,30"}
if __name__ == "__main__":
    launch(SPEC)
