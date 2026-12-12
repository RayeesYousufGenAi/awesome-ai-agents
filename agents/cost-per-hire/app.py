import sys
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parents[2]))
from agent_runtime.metrics_ui import launch
SPEC = {"name":"Cost Per Hire","category":"HR","input":"recruiting_cost,hires","example":"2000,5","task":"Calculate aggregate recruiting cost per hire.","mode":"cost-per-hire"}
if __name__ == "__main__":
    launch(SPEC)
