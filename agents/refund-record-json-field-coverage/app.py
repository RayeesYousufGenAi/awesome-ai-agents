import sys
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parents[2]))
from agent_runtime.json_records_ui import launch
SPEC = {"name":"Refund Record Json Field Coverage","category":"JSON record analytics","mode":"field-coverage","fields":["refund_id","amount","reason"],"task":"Analyze refund-record JSON records with declared fields refund_id, amount, reason. Calculate presence counts for each required field. Interpret only computed evidence.","example":"[\n  {\n    \"refund_id\": \"example-1\",\n    \"amount\": \"sample\",\n    \"reason\": \"sample\"\n  }\n]"}
if __name__ == "__main__":
    launch(SPEC)
