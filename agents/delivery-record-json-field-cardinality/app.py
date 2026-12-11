import sys
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parents[2]))
from agent_runtime.json_records_ui import launch
SPEC = {"name":"Delivery Record Json Field Cardinality","category":"JSON record analytics","mode":"field-cardinality","fields":["delivery_id","tracking_number","status"],"task":"Analyze delivery-record JSON records with declared fields delivery_id, tracking_number, status. Count distinct values per required field. Interpret only computed evidence.","example":"[\n  {\n    \"delivery_id\": \"example-1\",\n    \"tracking_number\": \"sample\",\n    \"status\": \"sample\"\n  }\n]"}
if __name__ == "__main__":
    launch(SPEC)
