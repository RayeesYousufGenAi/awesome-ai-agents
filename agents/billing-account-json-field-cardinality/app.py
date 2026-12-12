import sys
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parents[2]))
from agent_runtime.json_records_ui import launch
SPEC = {"name":"Billing Account Json Field Cardinality","category":"JSON record analytics","mode":"field-cardinality","fields":["account_id","plan","currency"],"task":"Analyze billing-account JSON records with declared fields account_id, plan, currency. Count distinct values per required field. Interpret only computed evidence.","example":"[\n  {\n    \"account_id\": \"example-1\",\n    \"plan\": \"sample\",\n    \"currency\": \"sample\"\n  }\n]"}
if __name__ == "__main__":
    launch(SPEC)
