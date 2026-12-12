import sys
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parents[2]))
from agent_runtime.json_records_ui import launch
SPEC = {"name":"Product Catalog Json Unknown Keys","category":"JSON record analytics","mode":"unknown-keys","fields":["sku","price","currency"],"task":"Analyze product-catalog JSON records with declared fields sku, price, currency. Report keys outside the declared field set. Interpret only computed evidence.","example":"[\n  {\n    \"sku\": \"example-1\",\n    \"price\": \"sample\",\n    \"currency\": \"sample\"\n  }\n]"}
if __name__ == "__main__":
    launch(SPEC)
