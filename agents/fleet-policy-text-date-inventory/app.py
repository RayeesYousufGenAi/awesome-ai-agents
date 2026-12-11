import sys
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parents[2]))
from agent_runtime.text_checks_ui import launch
SPEC = {"name":"Fleet Policy Text Date Inventory","category":"Document text analytics","mode":"date-inventory","keywords":["vehicle","inspection","driver"],"task":"Analyze supplied fleet-policy text. Extract ISO-style dates and report invalid calendar dates. Domain context: vehicle, inspection, driver. Interpret computed evidence only; do not infer legal compliance or factual accuracy.","example":"# Sample fleet-policy\nvehicle: example\nDate: 2026-01-01\nTODO: review"}
if __name__ == "__main__":
    launch(SPEC)
