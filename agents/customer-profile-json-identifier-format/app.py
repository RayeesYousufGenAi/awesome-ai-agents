import sys
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parents[2]))
from agent_runtime.json_records_ui import launch
SPEC = {"name":"Customer Profile Json Identifier Format","category":"JSON record analytics","mode":"identifier-format","fields":["customer_id","email","status"],"task":"Analyze customer-profile JSON records with declared fields customer_id, email, status. Report missing or non-string identifiers. Interpret only computed evidence.","example":"[\n  {\n    \"customer_id\": \"example-1\",\n    \"email\": \"sample\",\n    \"status\": \"sample\"\n  }\n]"}
if __name__ == "__main__":
    launch(SPEC)
