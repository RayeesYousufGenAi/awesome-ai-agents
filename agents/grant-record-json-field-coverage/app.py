import sys
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parents[2]))
from agent_runtime.json_records_ui import launch
SPEC = {"name":"Grant Record Json Field Coverage","category":"JSON record analytics","mode":"field-coverage","fields":["grant_id","amount","purpose"],"task":"Analyze grant-record JSON records with declared fields grant_id, amount, purpose. Calculate presence counts for each required field. Interpret only computed evidence.","example":"[\n  {\n    \"grant_id\": \"example-1\",\n    \"amount\": \"sample\",\n    \"purpose\": \"sample\"\n  }\n]"}
if __name__ == "__main__":
    launch(SPEC)
