import sys
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parents[2]))
from agent_runtime.json_records_ui import launch
SPEC = {"name":"Warehouse Bin Json Field Coverage","category":"JSON record analytics","mode":"field-coverage","fields":["bin_id","zone","capacity"],"task":"Analyze warehouse-bin JSON records with declared fields bin_id, zone, capacity. Calculate presence counts for each required field. Interpret only computed evidence.","example":"[\n  {\n    \"bin_id\": \"example-1\",\n    \"zone\": \"sample\",\n    \"capacity\": \"sample\"\n  }\n]"}
if __name__ == "__main__":
    launch(SPEC)
