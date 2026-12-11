import sys
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parents[2]))
from agent_runtime.metrics_ui import launch
SPEC = {"name":"Email Click Rate","category":"Marketing","input":"unique_clicks,delivered","example":"20,1000","task":"Calculate unique click rate percentage.","mode":"email-click-rate"}
if __name__ == "__main__":
    launch(SPEC)
