import sys
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parents[2]))
from agent_runtime.metrics_ui import launch
SPEC = {"name":"Mean Time To Repair","category":"IT","input":"repair_minutes,incidents","example":"120,4","task":"Calculate mean repair duration.","mode":"mean-time-to-repair"}
if __name__ == "__main__":
    launch(SPEC)
