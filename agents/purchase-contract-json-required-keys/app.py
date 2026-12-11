import sys
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parents[2]))
from agent_runtime.json_records_ui import launch
SPEC = {"name":"Purchase Contract Json Required Keys","category":"JSON record analytics","mode":"required-keys","fields":["contract_id","supplier_id","expiry_date"],"task":"Analyze purchase-contract JSON records with declared fields contract_id, supplier_id, expiry_date. Report missing required keys. Interpret only computed evidence.","example":"[\n  {\n    \"contract_id\": \"example-1\",\n    \"supplier_id\": \"sample\",\n    \"expiry_date\": \"sample\"\n  }\n]"}
if __name__ == "__main__":
    launch(SPEC)
