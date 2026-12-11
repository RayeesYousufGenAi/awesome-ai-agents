import sys
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parents[2]))
from agent_runtime.reconcile_ui import launch
SPEC = {"name":"Customer Reconcile Coverage Summary","category":"Dataset reconciliation","mode":"coverage-summary","fields":["customer_id","status"],"task":"Reconcile two customer datasets using customer_id and status. Report counts of matched and unmatched identifiers. Interpret computed evidence only.","example":"customer_id,status\na,10\nb,20\n---\ncustomer_id,status\na,12\nc,30"}
if __name__ == "__main__":
    launch(SPEC)
