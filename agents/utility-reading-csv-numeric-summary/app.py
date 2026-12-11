import sys
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parents[2]))
from agent_runtime.record_checks_ui import launch
SPEC = {"name":"Utility Reading Csv Numeric Summary","category":"Record analytics","mode":"numeric-summary","fields":["meter_id","consumption","reading_date"],"task":"Analyze utility-reading CSV records with identifier meter_id, numeric field consumption, and date field reading_date. Calculate count, sum, minimum, maximum and mean of numeric values. Interpret only calculated evidence.","example":"meter_id,consumption,reading_date\nexample-1,10,2026-01-01\nexample-2,20,2026-02-01"}
if __name__ == "__main__":
    launch(SPEC)
