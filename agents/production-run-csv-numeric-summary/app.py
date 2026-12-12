import sys
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parents[2]))
from agent_runtime.record_checks_ui import launch
SPEC = {"name":"Production Run Csv Numeric Summary","category":"Record analytics","mode":"numeric-summary","fields":["batch_id","output_units","production_date"],"task":"Analyze production-run CSV records with identifier batch_id, numeric field output_units, and date field production_date. Calculate count, sum, minimum, maximum and mean of numeric values. Interpret only calculated evidence.","example":"batch_id,output_units,production_date\nexample-1,10,2026-01-01\nexample-2,20,2026-02-01"}
if __name__ == "__main__":
    launch(SPEC)
