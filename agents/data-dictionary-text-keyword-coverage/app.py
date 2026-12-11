import sys
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parents[2]))
from agent_runtime.text_checks_ui import launch
SPEC = {"name":"Data Dictionary Text Keyword Coverage","category":"Document text analytics","mode":"keyword-coverage","keywords":["field","type","definition"],"task":"Analyze supplied data-dictionary text. Count occurrences of domain checklist phrases. Domain context: field, type, definition. Interpret computed evidence only; do not infer legal compliance or factual accuracy.","example":"# Sample data-dictionary\nfield: example\nDate: 2026-01-01\nTODO: review"}
if __name__ == "__main__":
    launch(SPEC)
