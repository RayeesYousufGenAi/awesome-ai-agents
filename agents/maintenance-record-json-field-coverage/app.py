import sys
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parents[2]))
from agent_runtime.json_records_ui import launch
SPEC = {"name":"Maintenance Record Json Field Coverage","category":"JSON record analytics","mode":"field-coverage","fields":["work_order_id","asset_id","status"],"task":"Analyze maintenance-record JSON records with declared fields work_order_id, asset_id, status. Calculate presence counts for each required field. Interpret only computed evidence.","example":"[\n  {\n    \"work_order_id\": \"example-1\",\n    \"asset_id\": \"sample\",\n    \"status\": \"sample\"\n  }\n]"}
if __name__ == "__main__":
    launch(SPEC)
