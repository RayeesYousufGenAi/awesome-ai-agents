import sys
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parents[2]))
from agent_runtime.record_checks_ui import launch
SPEC = {"name":"Test Execution Csv Numeric Summary","category":"Record analytics","mode":"numeric-summary","fields":["test_id","duration_seconds","execution_date"],"task":"Analyze test-execution CSV records with identifier test_id, numeric field duration_seconds, and date field execution_date. Calculate count, sum, minimum, maximum and mean of numeric values. Interpret only calculated evidence.","example":"test_id,duration_seconds,execution_date\nexample-1,10,2026-01-01\nexample-2,20,2026-02-01"}
if __name__ == "__main__":
    launch(SPEC)
