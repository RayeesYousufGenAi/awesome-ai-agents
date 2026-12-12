import sys
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parents[2]))
from agent_runtime.text_checks_ui import launch
SPEC = {"name":"Customer Email Text Number Inventory","category":"Document text analytics","mode":"number-inventory","keywords":["request","response","next step"],"task":"Analyze supplied customer-email text. Extract numeric tokens without interpreting their meaning. Domain context: request, response, next step. Interpret computed evidence only; do not infer legal compliance or factual accuracy.","example":"# Sample customer-email\nrequest: example\nDate: 2026-01-01\nTODO: review"}
if __name__ == "__main__":
    launch(SPEC)
