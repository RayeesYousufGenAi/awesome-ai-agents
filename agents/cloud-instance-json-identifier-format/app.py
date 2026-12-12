import sys
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parents[2]))
from agent_runtime.json_records_ui import launch
SPEC = {"name":"Cloud Instance Json Identifier Format","category":"JSON record analytics","mode":"identifier-format","fields":["instance_id","region","instance_type"],"task":"Analyze cloud-instance JSON records with declared fields instance_id, region, instance_type. Report missing or non-string identifiers. Interpret only computed evidence.","example":"[\n  {\n    \"instance_id\": \"example-1\",\n    \"region\": \"sample\",\n    \"instance_type\": \"sample\"\n  }\n]"}
if __name__ == "__main__":
    launch(SPEC)
