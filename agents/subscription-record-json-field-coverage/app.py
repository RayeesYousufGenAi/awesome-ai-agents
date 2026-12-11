import sys
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parents[2]))
from agent_runtime.json_records_ui import launch
SPEC = {"name":"Subscription Record Json Field Coverage","category":"JSON record analytics","mode":"field-coverage","fields":["subscription_id","plan","status"],"task":"Analyze subscription-record JSON records with declared fields subscription_id, plan, status. Calculate presence counts for each required field. Interpret only computed evidence.","example":"[\n  {\n    \"subscription_id\": \"example-1\",\n    \"plan\": \"sample\",\n    \"status\": \"sample\"\n  }\n]"}
if __name__ == "__main__":
    launch(SPEC)
