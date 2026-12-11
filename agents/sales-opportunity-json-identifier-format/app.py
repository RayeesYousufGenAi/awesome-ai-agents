import sys
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parents[2]))
from agent_runtime.json_records_ui import launch
SPEC = {"name":"Sales Opportunity Json Identifier Format","category":"JSON record analytics","mode":"identifier-format","fields":["opportunity_id","value","stage"],"task":"Analyze sales-opportunity JSON records with declared fields opportunity_id, value, stage. Report missing or non-string identifiers. Interpret only computed evidence.","example":"[\n  {\n    \"opportunity_id\": \"example-1\",\n    \"value\": \"sample\",\n    \"stage\": \"sample\"\n  }\n]"}
if __name__ == "__main__":
    launch(SPEC)
