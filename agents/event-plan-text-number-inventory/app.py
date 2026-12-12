import sys
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parents[2]))
from agent_runtime.text_checks_ui import launch
SPEC = {"name":"Event Plan Text Number Inventory","category":"Document text analytics","mode":"number-inventory","keywords":["venue","schedule","contact"],"task":"Analyze supplied event-plan text. Extract numeric tokens without interpreting their meaning. Domain context: venue, schedule, contact. Interpret computed evidence only; do not infer legal compliance or factual accuracy.","example":"# Sample event-plan\nvenue: example\nDate: 2026-01-01\nTODO: review"}
if __name__ == "__main__":
    launch(SPEC)
