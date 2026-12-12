import sys
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parents[2]))
from agent_runtime.record_checks_ui import launch
SPEC = {"name":"Support Ticket Csv Numeric Summary","category":"Record analytics","mode":"numeric-summary","fields":["ticket_id","handling_minutes","created_date"],"task":"Analyze support-ticket CSV records with identifier ticket_id, numeric field handling_minutes, and date field created_date. Calculate count, sum, minimum, maximum and mean of numeric values. Interpret only calculated evidence.","example":"ticket_id,handling_minutes,created_date\nexample-1,10,2026-01-01\nexample-2,20,2026-02-01"}
if __name__ == "__main__":
    launch(SPEC)
