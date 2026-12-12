import sys
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parents[2]))
from agent_runtime.reconcile_ui import launch
SPEC = {"name":"Credit Note Reconcile Numeric Total Delta","category":"Dataset reconciliation","mode":"numeric-total-delta","fields":["note_id","amount"],"task":"Reconcile two credit-note datasets using note_id and amount. Compare numeric totals across both datasets. Interpret computed evidence only.","example":"note_id,amount\na,10\nb,20\n---\nnote_id,amount\na,12\nc,30"}
if __name__ == "__main__":
    launch(SPEC)
