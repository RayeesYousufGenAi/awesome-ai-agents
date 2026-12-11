import sys
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parents[2]))
from agent_runtime.json_records_ui import launch
SPEC = {"name":"Campaign Record Json Empty Strings","category":"JSON record analytics","mode":"empty-strings","fields":["campaign_id","channel","budget"],"task":"Analyze campaign-record JSON records with declared fields campaign_id, channel, budget. Report empty or whitespace-only required strings. Interpret only computed evidence.","example":"[\n  {\n    \"campaign_id\": \"example-1\",\n    \"channel\": \"sample\",\n    \"budget\": \"sample\"\n  }\n]"}
if __name__ == "__main__":
    launch(SPEC)
