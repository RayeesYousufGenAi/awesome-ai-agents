import sys
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parents[2]))
from agent_runtime.text_checks_ui import launch
SPEC = {"name":"Budget Narrative Text Heading Inventory","category":"Document text analytics","mode":"heading-inventory","keywords":["cost","assumption","variance"],"task":"Analyze supplied budget-narrative text. Extract Markdown heading levels and titles. Domain context: cost, assumption, variance. Interpret computed evidence only; do not infer legal compliance or factual accuracy.","example":"# Sample budget-narrative\ncost: example\nDate: 2026-01-01\nTODO: review"}
if __name__ == "__main__":
    launch(SPEC)
