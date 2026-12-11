import sys
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parents[2]))
from agent_runtime.text_checks_ui import launch
SPEC = {"name":"Customer Email Text Term Frequency","category":"Document text analytics","mode":"term-frequency","keywords":["request","response","next step"],"task":"Analyze supplied customer-email text. Report most frequent normalized words of at least three characters. Domain context: request, response, next step. Interpret computed evidence only; do not infer legal compliance or factual accuracy.","example":"# Sample customer-email\nrequest: example\nDate: 2026-01-01\nTODO: review"}
if __name__ == "__main__":
    launch(SPEC)
