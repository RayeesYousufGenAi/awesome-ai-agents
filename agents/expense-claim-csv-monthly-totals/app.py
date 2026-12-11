import sys
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parents[2]))
from agent_runtime.record_checks_ui import launch
SPEC = {"name":"Expense Claim Csv Monthly Totals","category":"Record analytics","mode":"monthly-totals","fields":["claim_id","amount","claim_date"],"task":"Analyze expense-claim CSV records with identifier claim_id, numeric field amount, and date field claim_date. Aggregate numeric values by ISO calendar month. Interpret only calculated evidence.","example":"claim_id,amount,claim_date\nexample-1,10,2026-01-01\nexample-2,20,2026-02-01"}
if __name__ == "__main__":
    launch(SPEC)
