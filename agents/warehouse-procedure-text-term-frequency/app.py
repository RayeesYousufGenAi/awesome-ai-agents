import sys
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parents[2]))
from agent_runtime.text_checks_ui import launch
SPEC = {"name":"Warehouse Procedure Text Term Frequency","category":"Document text analytics","mode":"term-frequency","keywords":["receipt","storage","dispatch"],"task":"Analyze supplied warehouse-procedure text. Report most frequent normalized words of at least three characters. Domain context: receipt, storage, dispatch. Interpret computed evidence only; do not infer legal compliance or factual accuracy.","example":"# Sample warehouse-procedure\nreceipt: example\nDate: 2026-01-01\nTODO: review"}
if __name__ == "__main__":
    launch(SPEC)
