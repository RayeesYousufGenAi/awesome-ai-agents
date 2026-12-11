import sys
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parents[2]))
from agent_runtime.json_records_ui import launch
SPEC = {"name":"Library Item Json Identifier Format","category":"JSON record analytics","mode":"identifier-format","fields":["item_id","title","format"],"task":"Analyze library-item JSON records with declared fields item_id, title, format. Report missing or non-string identifiers. Interpret only computed evidence.","example":"[\n  {\n    \"item_id\": \"example-1\",\n    \"title\": \"sample\",\n    \"format\": \"sample\"\n  }\n]"}
if __name__ == "__main__":
    launch(SPEC)
