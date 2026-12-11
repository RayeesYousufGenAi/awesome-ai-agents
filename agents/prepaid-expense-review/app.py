import sys
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parents[2]))
from agent_runtime.ui import launch
SPEC = {"name":"Prepaid Expense Review","category":"Finance","task":"Compare supplied prepaid balances with service periods and amortization schedules.","input":"Paste relevant anonymized records and criteria."}
if __name__ == "__main__":
    launch(SPEC)
