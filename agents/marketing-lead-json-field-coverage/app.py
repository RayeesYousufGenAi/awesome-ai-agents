import sys
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parents[2]))
from agent_runtime.json_records_ui import launch
SPEC = {"name":"Marketing Lead Json Field Coverage","category":"JSON record analytics","mode":"field-coverage","fields":["lead_id","source","stage"],"task":"Analyze marketing-lead JSON records with declared fields lead_id, source, stage. Calculate presence counts for each required field. Interpret only computed evidence.","example":"[\n  {\n    \"lead_id\": \"example-1\",\n    \"source\": \"sample\",\n    \"stage\": \"sample\"\n  }\n]"}
if __name__ == "__main__":
    launch(SPEC)
