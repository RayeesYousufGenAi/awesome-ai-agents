import sys
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parents[2]))
from agent_runtime.json_records_ui import launch
SPEC = {"name":"Deployment Record Json Field Coverage","category":"JSON record analytics","mode":"field-coverage","fields":["deployment_id","environment","version"],"task":"Analyze deployment-record JSON records with declared fields deployment_id, environment, version. Calculate presence counts for each required field. Interpret only computed evidence.","example":"[\n  {\n    \"deployment_id\": \"example-1\",\n    \"environment\": \"sample\",\n    \"version\": \"sample\"\n  }\n]"}
if __name__ == "__main__":
    launch(SPEC)
