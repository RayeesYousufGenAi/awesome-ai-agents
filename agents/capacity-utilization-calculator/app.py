import sys
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parents[2]))
from agent_runtime.business_ui import launch
SPEC = {"name":"Capacity Utilization Calculator","mode":"capacity","input":"used,available","example":"80,100","task":"Explain capacity utilization and bottlenecks.","category":"Business"}
if __name__ == "__main__":
    launch(SPEC)
