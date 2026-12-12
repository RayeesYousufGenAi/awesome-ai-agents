import sys
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parents[2]))
from agent_runtime.json_records_ui import launch
SPEC = {"name":"Supplier Profile Json Null Values","category":"JSON record analytics","mode":"null-values","fields":["supplier_id","country","status"],"task":"Analyze supplier-profile JSON records with declared fields supplier_id, country, status. Count null values in required fields. Interpret only computed evidence.","example":"[\n  {\n    \"supplier_id\": \"example-1\",\n    \"country\": \"sample\",\n    \"status\": \"sample\"\n  }\n]"}
if __name__ == "__main__":
    launch(SPEC)
