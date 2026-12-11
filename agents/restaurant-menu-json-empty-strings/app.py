import sys
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parents[2]))
from agent_runtime.json_records_ui import launch
SPEC = {"name":"Restaurant Menu Json Empty Strings","category":"JSON record analytics","mode":"empty-strings","fields":["item_id","price","category"],"task":"Analyze restaurant-menu JSON records with declared fields item_id, price, category. Report empty or whitespace-only required strings. Interpret only computed evidence.","example":"[\n  {\n    \"item_id\": \"example-1\",\n    \"price\": \"sample\",\n    \"category\": \"sample\"\n  }\n]"}
if __name__ == "__main__":
    launch(SPEC)
