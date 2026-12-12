import sys
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parents[2]))
from agent_runtime.json_records_ui import launch
SPEC = {"name":"Access Policy Json Field Cardinality","category":"JSON record analytics","mode":"field-cardinality","fields":["policy_id","resource","permission"],"task":"Analyze access-policy JSON records with declared fields policy_id, resource, permission. Count distinct values per required field. Interpret only computed evidence.","example":"[\n  {\n    \"policy_id\": \"example-1\",\n    \"resource\": \"sample\",\n    \"permission\": \"sample\"\n  }\n]"}
if __name__ == "__main__":
    launch(SPEC)
