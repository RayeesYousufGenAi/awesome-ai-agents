import sys
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parents[2]))
from agent_runtime.json_records_ui import launch
SPEC = {"name":"Product Catalog Json Null Values","category":"JSON record analytics","mode":"null-values","fields":["sku","price","currency"],"task":"Analyze product-catalog JSON records with declared fields sku, price, currency. Count null values in required fields. Interpret only computed evidence.","example":"[\n  {\n    \"sku\": \"example-1\",\n    \"price\": \"sample\",\n    \"currency\": \"sample\"\n  }\n]"}
if __name__ == "__main__":
    launch(SPEC)
