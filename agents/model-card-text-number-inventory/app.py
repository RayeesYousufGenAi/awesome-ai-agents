import sys
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parents[2]))
from agent_runtime.text_checks_ui import launch
SPEC = {"name":"Model Card Text Number Inventory","category":"Document text analytics","mode":"number-inventory","keywords":["intended use","limitation","evaluation"],"task":"Analyze supplied model-card text. Extract numeric tokens without interpreting their meaning. Domain context: intended use, limitation, evaluation. Interpret computed evidence only; do not infer legal compliance or factual accuracy.","example":"# Sample model-card\nintended use: example\nDate: 2026-01-01\nTODO: review"}
if __name__ == "__main__":
    launch(SPEC)
