import sys
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parents[2]))
from agent_runtime.text_checks_ui import launch
SPEC = {"name":"Grant Proposal Text Heading Inventory","category":"Document text analytics","mode":"heading-inventory","keywords":["objective","budget","outcome"],"task":"Analyze supplied grant-proposal text. Extract Markdown heading levels and titles. Domain context: objective, budget, outcome. Interpret computed evidence only; do not infer legal compliance or factual accuracy.","example":"# Sample grant-proposal\nobjective: example\nDate: 2026-01-01\nTODO: review"}
if __name__ == "__main__":
    launch(SPEC)
