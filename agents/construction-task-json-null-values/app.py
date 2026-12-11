import sys
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parents[2]))
from agent_runtime.json_records_ui import launch
SPEC = {"name":"Construction Task Json Null Values","category":"JSON record analytics","mode":"null-values","fields":["task_id","site","status"],"task":"Analyze construction-task JSON records with declared fields task_id, site, status. Count null values in required fields. Interpret only computed evidence.","example":"[\n  {\n    \"task_id\": \"example-1\",\n    \"site\": \"sample\",\n    \"status\": \"sample\"\n  }\n]"}
if __name__ == "__main__":
    launch(SPEC)
