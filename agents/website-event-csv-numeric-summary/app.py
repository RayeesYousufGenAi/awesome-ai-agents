import sys
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parents[2]))
from agent_runtime.record_checks_ui import launch
SPEC = {"name":"Website Event Csv Numeric Summary","category":"Record analytics","mode":"numeric-summary","fields":["event_id","event_count","event_date"],"task":"Analyze website-event CSV records with identifier event_id, numeric field event_count, and date field event_date. Calculate count, sum, minimum, maximum and mean of numeric values. Interpret only calculated evidence.","example":"event_id,event_count,event_date\nexample-1,10,2026-01-01\nexample-2,20,2026-02-01"}
if __name__ == "__main__":
    launch(SPEC)
