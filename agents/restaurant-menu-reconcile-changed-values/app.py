import sys
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parents[2]))
from agent_runtime.reconcile_ui import launch
SPEC = {"name":"Restaurant Menu Reconcile Changed Values","category":"Dataset reconciliation","mode":"changed-values","fields":["item_id","price"],"task":"Reconcile two restaurant-menu datasets using item_id and price. Report differing values for matched identifiers. Interpret computed evidence only.","example":"item_id,price\na,10\nb,20\n---\nitem_id,price\na,12\nc,30"}
if __name__ == "__main__":
    launch(SPEC)
