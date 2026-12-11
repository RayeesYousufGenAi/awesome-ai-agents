import sys
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parents[2]))
from agent_runtime.json_records_ui import launch
SPEC = {"name":"Audit Finding Json Exact Duplicates","category":"JSON record analytics","mode":"exact-duplicates","fields":["finding_id","severity","status"],"task":"Analyze audit-finding JSON records with declared fields finding_id, severity, status. Identify identical JSON objects. Interpret only computed evidence.","example":"[\n  {\n    \"finding_id\": \"example-1\",\n    \"severity\": \"sample\",\n    \"status\": \"sample\"\n  }\n]"}
if __name__ == "__main__":
    launch(SPEC)
