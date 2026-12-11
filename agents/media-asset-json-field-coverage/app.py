import sys
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parents[2]))
from agent_runtime.json_records_ui import launch
SPEC = {"name":"Media Asset Json Field Coverage","category":"JSON record analytics","mode":"field-coverage","fields":["media_id","format","rights"],"task":"Analyze media-asset JSON records with declared fields media_id, format, rights. Calculate presence counts for each required field. Interpret only computed evidence.","example":"[\n  {\n    \"media_id\": \"example-1\",\n    \"format\": \"sample\",\n    \"rights\": \"sample\"\n  }\n]"}
if __name__ == "__main__":
    launch(SPEC)
