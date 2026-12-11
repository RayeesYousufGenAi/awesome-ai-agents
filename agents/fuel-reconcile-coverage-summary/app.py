import sys
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parents[2]))
from agent_runtime.reconcile_ui import launch
SPEC = {"name":"Fuel Reconcile Coverage Summary","category":"Dataset reconciliation","mode":"coverage-summary","fields":["receipt_id","volume"],"task":"Reconcile two fuel datasets using receipt_id and volume. Report counts of matched and unmatched identifiers. Interpret computed evidence only.","example":"receipt_id,volume\na,10\nb,20\n---\nreceipt_id,volume\na,12\nc,30"}
if __name__ == "__main__":
    launch(SPEC)
