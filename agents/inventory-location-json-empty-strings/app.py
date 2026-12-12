import sys
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parents[2]))
from agent_runtime.json_records_ui import launch
SPEC = {"name":"Inventory Location Json Empty Strings","category":"JSON record analytics","mode":"empty-strings","fields":["location_id","warehouse","capacity"],"task":"Analyze inventory-location JSON records with declared fields location_id, warehouse, capacity. Report empty or whitespace-only required strings. Interpret only computed evidence.","example":"[\n  {\n    \"location_id\": \"example-1\",\n    \"warehouse\": \"sample\",\n    \"capacity\": \"sample\"\n  }\n]"}
if __name__ == "__main__":
    launch(SPEC)
