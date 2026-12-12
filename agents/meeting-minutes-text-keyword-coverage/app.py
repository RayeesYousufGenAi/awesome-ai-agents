import sys
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parents[2]))
from agent_runtime.text_checks_ui import launch
SPEC = {"name":"Meeting Minutes Text Keyword Coverage","category":"Document text analytics","mode":"keyword-coverage","keywords":["decision","owner","deadline"],"task":"Analyze supplied meeting-minutes text. Count occurrences of domain checklist phrases. Domain context: decision, owner, deadline. Interpret computed evidence only; do not infer legal compliance or factual accuracy.","example":"# Sample meeting-minutes\ndecision: example\nDate: 2026-01-01\nTODO: review"}
if __name__ == "__main__":
    launch(SPEC)
