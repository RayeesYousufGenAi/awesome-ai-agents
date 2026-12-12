import sys
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parents[2]))
from agent_runtime.json_records_ui import launch
SPEC = {"name":"Incident Record Json Field Coverage","category":"JSON record analytics","mode":"field-coverage","fields":["incident_id","severity","owner"],"task":"Analyze incident-record JSON records with declared fields incident_id, severity, owner. Calculate presence counts for each required field. Interpret only computed evidence.","example":"[\n  {\n    \"incident_id\": \"example-1\",\n    \"severity\": \"sample\",\n    \"owner\": \"sample\"\n  }\n]"}
if __name__ == "__main__":
    launch(SPEC)
