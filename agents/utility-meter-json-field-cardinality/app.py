import sys
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parents[2]))
from agent_runtime.json_records_ui import launch
SPEC = {"name":"Utility Meter Json Field Cardinality","category":"JSON record analytics","mode":"field-cardinality","fields":["meter_id","unit","location"],"task":"Analyze utility-meter JSON records with declared fields meter_id, unit, location. Count distinct values per required field. Interpret only computed evidence.","example":"[\n  {\n    \"meter_id\": \"example-1\",\n    \"unit\": \"sample\",\n    \"location\": \"sample\"\n  }\n]"}
if __name__ == "__main__":
    launch(SPEC)
