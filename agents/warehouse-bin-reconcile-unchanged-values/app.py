import sys
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parents[2]))
from agent_runtime.reconcile_ui import launch
SPEC = {"name":"Warehouse Bin Reconcile Unchanged Values","category":"Dataset reconciliation","mode":"unchanged-values","fields":["bin_id","capacity"],"task":"Reconcile two warehouse-bin datasets using bin_id and capacity. List matched identifiers with equal values. Interpret computed evidence only.","example":"bin_id,capacity\na,10\nb,20\n---\nbin_id,capacity\na,12\nc,30"}
if __name__ == "__main__":
    launch(SPEC)
