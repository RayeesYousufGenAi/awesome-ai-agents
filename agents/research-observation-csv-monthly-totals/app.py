import sys
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parents[2]))
from agent_runtime.record_checks_ui import launch
SPEC = {"name":"Research Observation Csv Monthly Totals","category":"Record analytics","mode":"monthly-totals","fields":["observation_id","measurement","observation_date"],"task":"Analyze research-observation CSV records with identifier observation_id, numeric field measurement, and date field observation_date. Aggregate numeric values by ISO calendar month. Interpret only calculated evidence.","example":"observation_id,measurement,observation_date\nexample-1,10,2026-01-01\nexample-2,20,2026-02-01"}
if __name__ == "__main__":
    launch(SPEC)
