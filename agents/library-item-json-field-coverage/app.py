import sys
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parents[2]))
from agent_runtime.json_records_ui import launch
SPEC = {"name":"Library Item Json Field Coverage","category":"JSON record analytics","mode":"field-coverage","fields":["item_id","title","format"],"task":"Analyze library-item JSON records with declared fields item_id, title, format. Calculate presence counts for each required field. Interpret only computed evidence.","example":"[\n  {\n    \"item_id\": \"example-1\",\n    \"title\": \"sample\",\n    \"format\": \"sample\"\n  }\n]"}
if __name__ == "__main__":
    launch(SPEC)
