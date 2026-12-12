import sys
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parents[2]))
from agent_runtime.json_records_ui import launch
SPEC = {"name":"Insurance Claim Json Identifier Format","category":"JSON record analytics","mode":"identifier-format","fields":["claim_id","amount","status"],"task":"Analyze insurance-claim JSON records with declared fields claim_id, amount, status. Report missing or non-string identifiers. Interpret only computed evidence.","example":"[\n  {\n    \"claim_id\": \"example-1\",\n    \"amount\": \"sample\",\n    \"status\": \"sample\"\n  }\n]"}
if __name__ == "__main__":
    launch(SPEC)
