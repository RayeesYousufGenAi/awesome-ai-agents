import sys
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parents[2]))
from agent_runtime.record_checks_ui import launch
SPEC = {"name":"Product Return Csv Invalid Numbers","category":"Record analytics","mode":"invalid-numbers","fields":["return_id","refund_amount","return_date"],"task":"Analyze product-return CSV records with identifier return_id, numeric field refund_amount, and date field return_date. Identify rows with invalid or nonfinite numeric values. Interpret only calculated evidence.","example":"return_id,refund_amount,return_date\nexample-1,10,2026-01-01\nexample-2,20,2026-02-01"}
if __name__ == "__main__":
    launch(SPEC)
