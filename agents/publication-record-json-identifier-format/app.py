import sys
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parents[2]))
from agent_runtime.json_records_ui import launch
SPEC = {"name":"Publication Record Json Identifier Format","category":"JSON record analytics","mode":"identifier-format","fields":["article_id","title","revision"],"task":"Analyze publication-record JSON records with declared fields article_id, title, revision. Report missing or non-string identifiers. Interpret only computed evidence.","example":"[\n  {\n    \"article_id\": \"example-1\",\n    \"title\": \"sample\",\n    \"revision\": \"sample\"\n  }\n]"}
if __name__ == "__main__":
    launch(SPEC)
