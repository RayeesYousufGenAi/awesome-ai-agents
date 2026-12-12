import sys
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parents[2]))
from agent_runtime.json_records_ui import launch
SPEC = {"name":"Training Course Json Field Coverage","category":"JSON record analytics","mode":"field-coverage","fields":["course_id","title","duration"],"task":"Analyze training-course JSON records with declared fields course_id, title, duration. Calculate presence counts for each required field. Interpret only computed evidence.","example":"[\n  {\n    \"course_id\": \"example-1\",\n    \"title\": \"sample\",\n    \"duration\": \"sample\"\n  }\n]"}
if __name__ == "__main__":
    launch(SPEC)
