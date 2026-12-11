import sys
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parents[2]))
from agent_runtime.json_records_ui import launch
SPEC = {"name":"Research Sample Json Field Coverage","category":"JSON record analytics","mode":"field-coverage","fields":["sample_id","method","measurement"],"task":"Analyze research-sample JSON records with declared fields sample_id, method, measurement. Calculate presence counts for each required field. Interpret only computed evidence.","example":"[\n  {\n    \"sample_id\": \"example-1\",\n    \"method\": \"sample\",\n    \"measurement\": \"sample\"\n  }\n]"}
if __name__ == "__main__":
    launch(SPEC)
