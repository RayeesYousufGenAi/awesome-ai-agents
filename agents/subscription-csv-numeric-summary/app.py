import sys
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parents[2]))
from agent_runtime.record_checks_ui import launch
SPEC = {"name":"Subscription Csv Numeric Summary","category":"Record analytics","mode":"numeric-summary","fields":["subscription_id","monthly_fee","renewal_date"],"task":"Analyze subscription CSV records with identifier subscription_id, numeric field monthly_fee, and date field renewal_date. Calculate count, sum, minimum, maximum and mean of numeric values. Interpret only calculated evidence.","example":"subscription_id,monthly_fee,renewal_date\nexample-1,10,2026-01-01\nexample-2,20,2026-02-01"}
if __name__ == "__main__":
    launch(SPEC)
