import sys
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parents[2]))
from agent_runtime.record_checks_ui import launch
SPEC = {"name":"Vehicle Trip Csv Numeric Summary","category":"Record analytics","mode":"numeric-summary","fields":["trip_id","distance","trip_date"],"task":"Analyze vehicle-trip CSV records with identifier trip_id, numeric field distance, and date field trip_date. Calculate count, sum, minimum, maximum and mean of numeric values. Interpret only calculated evidence.","example":"trip_id,distance,trip_date\nexample-1,10,2026-01-01\nexample-2,20,2026-02-01"}
if __name__ == "__main__":
    launch(SPEC)
