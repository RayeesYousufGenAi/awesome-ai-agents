import sys
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parents[2]))
from agent_runtime.record_checks_ui import launch
SPEC = {"name":"Equipment Service Csv Numeric Summary","category":"Record analytics","mode":"numeric-summary","fields":["asset_id","service_cost","service_date"],"task":"Analyze equipment-service CSV records with identifier asset_id, numeric field service_cost, and date field service_date. Calculate count, sum, minimum, maximum and mean of numeric values. Interpret only calculated evidence.","example":"asset_id,service_cost,service_date\nexample-1,10,2026-01-01\nexample-2,20,2026-02-01"}
if __name__ == "__main__":
    launch(SPEC)
