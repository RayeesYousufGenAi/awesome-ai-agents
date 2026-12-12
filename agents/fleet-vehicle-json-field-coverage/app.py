import sys
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parents[2]))
from agent_runtime.json_records_ui import launch
SPEC = {"name":"Fleet Vehicle Json Field Coverage","category":"JSON record analytics","mode":"field-coverage","fields":["vehicle_id","registration","status"],"task":"Analyze fleet-vehicle JSON records with declared fields vehicle_id, registration, status. Calculate presence counts for each required field. Interpret only computed evidence.","example":"[\n  {\n    \"vehicle_id\": \"example-1\",\n    \"registration\": \"sample\",\n    \"status\": \"sample\"\n  }\n]"}
if __name__ == "__main__":
    launch(SPEC)
