import sys
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parents[2]))
from agent_runtime.text_checks_ui import launch
SPEC = {"name":"Maintenance Manual Text Date Inventory","category":"Document text analytics","mode":"date-inventory","keywords":["inspection","interval","procedure"],"task":"Analyze supplied maintenance-manual text. Extract ISO-style dates and report invalid calendar dates. Domain context: inspection, interval, procedure. Interpret computed evidence only; do not infer legal compliance or factual accuracy.","example":"# Sample maintenance-manual\ninspection: example\nDate: 2026-01-01\nTODO: review"}
if __name__ == "__main__":
    launch(SPEC)
