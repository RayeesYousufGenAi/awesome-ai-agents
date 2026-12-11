import sys
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parents[2]))
from agent_runtime.record_checks_ui import launch
SPEC = {"name":"Training Session Csv Monthly Totals","category":"Record analytics","mode":"monthly-totals","fields":["session_id","attendance","session_date"],"task":"Analyze training-session CSV records with identifier session_id, numeric field attendance, and date field session_date. Aggregate numeric values by ISO calendar month. Interpret only calculated evidence.","example":"session_id,attendance,session_date\nexample-1,10,2026-01-01\nexample-2,20,2026-02-01"}
if __name__ == "__main__":
    launch(SPEC)
