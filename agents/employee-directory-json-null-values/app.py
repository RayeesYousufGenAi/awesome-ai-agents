import sys
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parents[2]))
from agent_runtime.json_records_ui import launch
SPEC = {"name":"Employee Directory Json Null Values","category":"JSON record analytics","mode":"null-values","fields":["employee_id","department","role"],"task":"Analyze employee-directory JSON records with declared fields employee_id, department, role. Count null values in required fields. Interpret only computed evidence.","example":"[\n  {\n    \"employee_id\": \"example-1\",\n    \"department\": \"sample\",\n    \"role\": \"sample\"\n  }\n]"}
if __name__ == "__main__":
    launch(SPEC)
