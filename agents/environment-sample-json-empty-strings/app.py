import sys
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parents[2]))
from agent_runtime.json_records_ui import launch
SPEC = {"name":"Environment Sample Json Empty Strings","category":"JSON record analytics","mode":"empty-strings","fields":["sample_id","parameter","unit"],"task":"Analyze environment-sample JSON records with declared fields sample_id, parameter, unit. Report empty or whitespace-only required strings. Interpret only computed evidence.","example":"[\n  {\n    \"sample_id\": \"example-1\",\n    \"parameter\": \"sample\",\n    \"unit\": \"sample\"\n  }\n]"}
if __name__ == "__main__":
    launch(SPEC)
