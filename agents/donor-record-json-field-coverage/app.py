import sys
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parents[2]))
from agent_runtime.json_records_ui import launch
SPEC = {"name":"Donor Record Json Field Coverage","category":"JSON record analytics","mode":"field-coverage","fields":["donor_id","region","consent"],"task":"Analyze donor-record JSON records with declared fields donor_id, region, consent. Calculate presence counts for each required field. Interpret only computed evidence.","example":"[\n  {\n    \"donor_id\": \"example-1\",\n    \"region\": \"sample\",\n    \"consent\": \"sample\"\n  }\n]"}
if __name__ == "__main__":
    launch(SPEC)
