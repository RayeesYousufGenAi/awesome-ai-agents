import sys
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parents[2]))
from agent_runtime.metrics_ui import launch
SPEC = {"name":"Mean Time Between Failures","category":"IT","input":"operating_hours,failures","example":"1000,5","task":"Calculate observed mean operating time between failures.","mode":"mean-time-between-failures"}
if __name__ == "__main__":
    launch(SPEC)
