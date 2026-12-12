import sys
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parents[2]))
from agent_runtime.text_checks_ui import launch
SPEC = {"name":"Test Plan Text Number Inventory","category":"Document text analytics","mode":"number-inventory","keywords":["scenario","expected result","coverage"],"task":"Analyze supplied test-plan text. Extract numeric tokens without interpreting their meaning. Domain context: scenario, expected result, coverage. Interpret computed evidence only; do not infer legal compliance or factual accuracy.","example":"# Sample test-plan\nscenario: example\nDate: 2026-01-01\nTODO: review"}
if __name__ == "__main__":
    launch(SPEC)
