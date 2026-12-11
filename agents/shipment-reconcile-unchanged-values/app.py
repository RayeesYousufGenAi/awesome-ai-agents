import sys
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parents[2]))
from agent_runtime.reconcile_ui import launch
SPEC = {"name":"Shipment Reconcile Unchanged Values","category":"Dataset reconciliation","mode":"unchanged-values","fields":["shipment_id","weight"],"task":"Reconcile two shipment datasets using shipment_id and weight. List matched identifiers with equal values. Interpret computed evidence only.","example":"shipment_id,weight\na,10\nb,20\n---\nshipment_id,weight\na,12\nc,30"}
if __name__ == "__main__":
    launch(SPEC)
