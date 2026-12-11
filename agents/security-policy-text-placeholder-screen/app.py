import sys
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parents[2]))
from agent_runtime.text_checks_ui import launch
SPEC = {"name":"Security Policy Text Placeholder Screen","category":"Document text analytics","mode":"placeholder-screen","keywords":["scope","control","exception"],"task":"Analyze supplied security-policy text. Find TODO, TBD, FIXME and placeholder markers. Domain context: scope, control, exception. Interpret computed evidence only; do not infer legal compliance or factual accuracy.","example":"# Sample security-policy\nscope: example\nDate: 2026-01-01\nTODO: review"}
if __name__ == "__main__":
    launch(SPEC)
