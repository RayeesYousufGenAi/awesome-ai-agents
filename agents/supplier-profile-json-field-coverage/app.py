import sys
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parents[2]))
from agent_runtime.json_records_ui import launch
SPEC = {"name":"Supplier Profile Json Field Coverage","category":"JSON record analytics","mode":"field-coverage","fields":["supplier_id","country","status"],"task":"Analyze supplier-profile JSON records with declared fields supplier_id, country, status. Calculate presence counts for each required field. Interpret only computed evidence.","example":"[\n  {\n    \"supplier_id\": \"example-1\",\n    \"country\": \"sample\",\n    \"status\": \"sample\"\n  }\n]"}
if __name__ == "__main__":
    launch(SPEC)
