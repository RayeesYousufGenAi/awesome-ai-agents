import sys
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parents[2]))
from agent_runtime.reconcile_ui import launch
SPEC = {"name":"Invoice Reconcile Numeric Total Delta","category":"Dataset reconciliation","mode":"numeric-total-delta","fields":["invoice_id","amount"],"task":"Reconcile two invoice datasets using invoice_id and amount. Compare numeric totals across both datasets. Interpret computed evidence only.","example":"invoice_id,amount\na,10\nb,20\n---\ninvoice_id,amount\na,12\nc,30"}
if __name__ == "__main__":
    launch(SPEC)
