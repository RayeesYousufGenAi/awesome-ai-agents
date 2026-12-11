import sys
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parents[2]))
from agent_runtime.json_records_ui import launch
SPEC = {"name":"Software Package Json Empty Strings","category":"JSON record analytics","mode":"empty-strings","fields":["package_id","version","license"],"task":"Analyze software-package JSON records with declared fields package_id, version, license. Report empty or whitespace-only required strings. Interpret only computed evidence.","example":"[\n  {\n    \"package_id\": \"example-1\",\n    \"version\": \"sample\",\n    \"license\": \"sample\"\n  }\n]"}
if __name__ == "__main__":
    launch(SPEC)
