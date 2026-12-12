import sys
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parents[2]))
from agent_runtime.text_checks_ui import launch
SPEC = {"name":"Utility Notice Text Date Inventory","category":"Document text analytics","mode":"date-inventory","keywords":["service","date","contact"],"task":"Analyze supplied utility-notice text. Extract ISO-style dates and report invalid calendar dates. Domain context: service, date, contact. Interpret computed evidence only; do not infer legal compliance or factual accuracy.","example":"# Sample utility-notice\nservice: example\nDate: 2026-01-01\nTODO: review"}
if __name__ == "__main__":
    launch(SPEC)
