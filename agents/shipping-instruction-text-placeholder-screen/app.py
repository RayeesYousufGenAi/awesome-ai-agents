import sys
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parents[2]))
from agent_runtime.text_checks_ui import launch
SPEC = {"name":"Shipping Instruction Text Placeholder Screen","category":"Document text analytics","mode":"placeholder-screen","keywords":["destination","carrier","reference"],"task":"Analyze supplied shipping-instruction text. Find TODO, TBD, FIXME and placeholder markers. Domain context: destination, carrier, reference. Interpret computed evidence only; do not infer legal compliance or factual accuracy.","example":"# Sample shipping-instruction\ndestination: example\nDate: 2026-01-01\nTODO: review"}
if __name__ == "__main__":
    launch(SPEC)
