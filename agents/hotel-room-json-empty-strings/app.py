import sys
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parents[2]))
from agent_runtime.json_records_ui import launch
SPEC = {"name":"Hotel Room Json Empty Strings","category":"JSON record analytics","mode":"empty-strings","fields":["room_id","room_type","availability"],"task":"Analyze hotel-room JSON records with declared fields room_id, room_type, availability. Report empty or whitespace-only required strings. Interpret only computed evidence.","example":"[\n  {\n    \"room_id\": \"example-1\",\n    \"room_type\": \"sample\",\n    \"availability\": \"sample\"\n  }\n]"}
if __name__ == "__main__":
    launch(SPEC)
