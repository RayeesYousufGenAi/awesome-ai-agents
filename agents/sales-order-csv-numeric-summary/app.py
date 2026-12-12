import sys
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parents[2]))
from agent_runtime.record_checks_ui import launch
SPEC = {"name":"Sales Order Csv Numeric Summary","category":"Record analytics","mode":"numeric-summary","fields":["order_id","order_value","order_date"],"task":"Analyze sales-order CSV records with identifier order_id, numeric field order_value, and date field order_date. Calculate count, sum, minimum, maximum and mean of numeric values. Interpret only calculated evidence.","example":"order_id,order_value,order_date\nexample-1,10,2026-01-01\nexample-2,20,2026-02-01"}
if __name__ == "__main__":
    launch(SPEC)
