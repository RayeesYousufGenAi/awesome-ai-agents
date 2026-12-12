import sys
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parents[2]))
from agent_runtime.metrics_ui import launch
SPEC = {"name":"Scrap Rate Calculator","category":"Manufacturing","input":"scrap_units,total_units","example":"5,100","task":"Calculate scrap percentage.","mode":"scrap-rate-calculator"}
if __name__ == "__main__":
    launch(SPEC)
