import sys
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parents[2]))
from agent_runtime.json_records_ui import launch
SPEC = {"name":"Cloud Instance Json Empty Strings","category":"JSON record analytics","mode":"empty-strings","fields":["instance_id","region","instance_type"],"task":"Analyze cloud-instance JSON records with declared fields instance_id, region, instance_type. Report empty or whitespace-only required strings. Interpret only computed evidence.","example":"[\n  {\n    \"instance_id\": \"example-1\",\n    \"region\": \"sample\",\n    \"instance_type\": \"sample\"\n  }\n]"}
if __name__ == "__main__":
    launch(SPEC)
