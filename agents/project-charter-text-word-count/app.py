import sys
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parents[2]))
from agent_runtime.text_checks_ui import launch
SPEC = {"name":"Project Charter Text Word Count","category":"Document text analytics","mode":"word-count","keywords":["scope","sponsor","objective"],"task":"Analyze supplied project-charter text. Count words, characters and nonempty lines. Domain context: scope, sponsor, objective. Interpret computed evidence only; do not infer legal compliance or factual accuracy.","example":"# Sample project-charter\nscope: example\nDate: 2026-01-01\nTODO: review"}
if __name__ == "__main__":
    launch(SPEC)
