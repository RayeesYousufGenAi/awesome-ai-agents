import sys
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parents[2]))
from agent_runtime.metrics_ui import launch
SPEC = {"name":"Revenue Per Employee","category":"Finance","input":"revenue,employees","example":"100000,20","task":"Calculate aggregate revenue per employee.","mode":"revenue-per-employee"}
if __name__ == "__main__":
    launch(SPEC)
