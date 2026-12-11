import sys
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parents[2]))
from agent_runtime.text_checks_ui import launch
SPEC = {"name":"Procurement Policy Text Term Frequency","category":"Document text analytics","mode":"term-frequency","keywords":["approval","threshold","record"],"task":"Analyze supplied procurement-policy text. Report most frequent normalized words of at least three characters. Domain context: approval, threshold, record. Interpret computed evidence only; do not infer legal compliance or factual accuracy.","example":"# Sample procurement-policy\napproval: example\nDate: 2026-01-01\nTODO: review"}
if __name__ == "__main__":
    launch(SPEC)
