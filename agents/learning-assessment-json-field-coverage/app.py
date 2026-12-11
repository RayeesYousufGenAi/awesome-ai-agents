import sys
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parents[2]))
from agent_runtime.json_records_ui import launch
SPEC = {"name":"Learning Assessment Json Field Coverage","category":"JSON record analytics","mode":"field-coverage","fields":["assessment_id","score","status"],"task":"Analyze learning-assessment JSON records with declared fields assessment_id, score, status. Calculate presence counts for each required field. Interpret only computed evidence.","example":"[\n  {\n    \"assessment_id\": \"example-1\",\n    \"score\": \"sample\",\n    \"status\": \"sample\"\n  }\n]"}
if __name__ == "__main__":
    launch(SPEC)
