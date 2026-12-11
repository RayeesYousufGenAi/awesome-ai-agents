import sys
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parents[2]))
from agent_runtime.text_checks_ui import launch
SPEC = {"name":"Environmental Report Text Heading Inventory","category":"Document text analytics","mode":"heading-inventory","keywords":["measurement","method","location"],"task":"Analyze supplied environmental-report text. Extract Markdown heading levels and titles. Domain context: measurement, method, location. Interpret computed evidence only; do not infer legal compliance or factual accuracy.","example":"# Sample environmental-report\nmeasurement: example\nDate: 2026-01-01\nTODO: review"}
if __name__ == "__main__":
    launch(SPEC)
