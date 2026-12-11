import sys
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parents[2]))
from agent_runtime.reconcile_ui import launch
SPEC = {"name":"Stock Transfer Reconcile Coverage Summary","category":"Dataset reconciliation","mode":"coverage-summary","fields":["transfer_id","quantity"],"task":"Reconcile two stock-transfer datasets using transfer_id and quantity. Report counts of matched and unmatched identifiers. Interpret computed evidence only.","example":"transfer_id,quantity\na,10\nb,20\n---\ntransfer_id,quantity\na,12\nc,30"}
if __name__ == "__main__":
    launch(SPEC)
