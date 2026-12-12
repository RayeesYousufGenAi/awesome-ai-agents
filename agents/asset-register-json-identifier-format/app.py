import sys
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parents[2]))
from agent_runtime.json_records_ui import launch
SPEC = {"name":"Asset Register Json Identifier Format","category":"JSON record analytics","mode":"identifier-format","fields":["asset_id","serial_number","custodian"],"task":"Analyze asset-register JSON records with declared fields asset_id, serial_number, custodian. Report missing or non-string identifiers. Interpret only computed evidence.","example":"[\n  {\n    \"asset_id\": \"example-1\",\n    \"serial_number\": \"sample\",\n    \"custodian\": \"sample\"\n  }\n]"}
if __name__ == "__main__":
    launch(SPEC)
