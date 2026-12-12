import sys
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parents[2]))
from agent_runtime.reconcile_ui import launch
SPEC = {"name":"Inventory Reconcile Numeric Delta","category":"Dataset reconciliation","mode":"numeric-delta","fields":["sku","quantity"],"task":"Reconcile two inventory datasets using sku and quantity. Calculate right minus left for matched numeric values. Interpret computed evidence only.","example":"sku,quantity\na,10\nb,20\n---\nsku,quantity\na,12\nc,30"}
if __name__ == "__main__":
    launch(SPEC)
