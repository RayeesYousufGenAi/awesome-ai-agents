import sys
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parents[2]))
from agent_runtime.record_checks_ui import launch
SPEC = {"name":"Cloud Resource Csv Numeric Summary","category":"Record analytics","mode":"numeric-summary","fields":["resource_id","monthly_cost","record_date"],"task":"Analyze cloud-resource CSV records with identifier resource_id, numeric field monthly_cost, and date field record_date. Calculate count, sum, minimum, maximum and mean of numeric values. Interpret only calculated evidence.","example":"resource_id,monthly_cost,record_date\nexample-1,10,2026-01-01\nexample-2,20,2026-02-01"}
if __name__ == "__main__":
    launch(SPEC)
