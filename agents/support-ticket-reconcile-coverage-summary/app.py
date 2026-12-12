import sys
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parents[2]))
from agent_runtime.reconcile_ui import launch
SPEC = {"name":"Support Ticket Reconcile Coverage Summary","category":"Dataset reconciliation","mode":"coverage-summary","fields":["ticket_id","priority"],"task":"Reconcile two support-ticket datasets using ticket_id and priority. Report counts of matched and unmatched identifiers. Interpret computed evidence only.","example":"ticket_id,priority\na,10\nb,20\n---\nticket_id,priority\na,12\nc,30"}
if __name__ == "__main__":
    launch(SPEC)
