import sys
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parents[2]))
from agent_runtime.record_checks_ui import launch
SPEC = {"name":"Warehouse Transfer Csv Invalid Numbers","category":"Record analytics","mode":"invalid-numbers","fields":["transfer_id","quantity","transfer_date"],"task":"Analyze warehouse-transfer CSV records with identifier transfer_id, numeric field quantity, and date field transfer_date. Identify rows with invalid or nonfinite numeric values. Interpret only calculated evidence.","example":"transfer_id,quantity,transfer_date\nexample-1,10,2026-01-01\nexample-2,20,2026-02-01"}
if __name__ == "__main__":
    launch(SPEC)
