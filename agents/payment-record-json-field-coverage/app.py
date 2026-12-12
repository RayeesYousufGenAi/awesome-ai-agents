import sys
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parents[2]))
from agent_runtime.json_records_ui import launch
SPEC = {"name":"Payment Record Json Field Coverage","category":"JSON record analytics","mode":"field-coverage","fields":["payment_id","amount","currency"],"task":"Analyze payment-record JSON records with declared fields payment_id, amount, currency. Calculate presence counts for each required field. Interpret only computed evidence.","example":"[\n  {\n    \"payment_id\": \"example-1\",\n    \"amount\": \"sample\",\n    \"currency\": \"sample\"\n  }\n]"}
if __name__ == "__main__":
    launch(SPEC)
