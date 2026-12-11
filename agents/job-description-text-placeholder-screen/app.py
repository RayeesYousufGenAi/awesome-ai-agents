import sys
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parents[2]))
from agent_runtime.text_checks_ui import launch
SPEC = {"name":"Job Description Text Placeholder Screen","category":"Document text analytics","mode":"placeholder-screen","keywords":["responsibility","qualification","location"],"task":"Analyze supplied job-description text. Find TODO, TBD, FIXME and placeholder markers. Domain context: responsibility, qualification, location. Interpret computed evidence only; do not infer legal compliance or factual accuracy.","example":"# Sample job-description\nresponsibility: example\nDate: 2026-01-01\nTODO: review"}
if __name__ == "__main__":
    launch(SPEC)
