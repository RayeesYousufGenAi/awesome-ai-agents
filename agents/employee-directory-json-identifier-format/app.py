import sys
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parents[2]))
from agent_runtime.json_records_ui import launch
SPEC = {"name":"Employee Directory Json Identifier Format","category":"JSON record analytics","mode":"identifier-format","fields":["employee_id","department","role"],"task":"Analyze employee-directory JSON records with declared fields employee_id, department, role. Report missing or non-string identifiers. Interpret only computed evidence.","example":"[\n  {\n    \"employee_id\": \"example-1\",\n    \"department\": \"sample\",\n    \"role\": \"sample\"\n  }\n]"}
if __name__ == "__main__":
    launch(SPEC)
