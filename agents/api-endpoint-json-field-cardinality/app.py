import sys
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parents[2]))
from agent_runtime.json_records_ui import launch
SPEC = {"name":"Api Endpoint Json Field Cardinality","category":"JSON record analytics","mode":"field-cardinality","fields":["endpoint_id","method","path"],"task":"Analyze api-endpoint JSON records with declared fields endpoint_id, method, path. Count distinct values per required field. Interpret only computed evidence.","example":"[\n  {\n    \"endpoint_id\": \"example-1\",\n    \"method\": \"sample\",\n    \"path\": \"sample\"\n  }\n]"}
if __name__ == "__main__":
    launch(SPEC)
