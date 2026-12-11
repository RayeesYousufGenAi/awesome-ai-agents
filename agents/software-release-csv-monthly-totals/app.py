import sys
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parents[2]))
from agent_runtime.record_checks_ui import launch
SPEC = {"name":"Software Release Csv Monthly Totals","category":"Record analytics","mode":"monthly-totals","fields":["release_id","defect_count","release_date"],"task":"Analyze software-release CSV records with identifier release_id, numeric field defect_count, and date field release_date. Aggregate numeric values by ISO calendar month. Interpret only calculated evidence.","example":"release_id,defect_count,release_date\nexample-1,10,2026-01-01\nexample-2,20,2026-02-01"}
if __name__ == "__main__":
    launch(SPEC)
