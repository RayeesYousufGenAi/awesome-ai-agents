import sys
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parents[2]))
from agent_runtime.reconcile_ui import launch
SPEC = {"name":"Support Ticket Reconcile Numeric Total Delta","category":"Dataset reconciliation","mode":"numeric-total-delta","fields":["ticket_id","priority"],"task":"Reconcile two support-ticket datasets using ticket_id and priority. Compare numeric totals across both datasets. Interpret computed evidence only.","example":"ticket_id,priority\na,10\nb,20\n---\nticket_id,priority\na,12\nc,30"}
if __name__ == "__main__":
    launch(SPEC)
