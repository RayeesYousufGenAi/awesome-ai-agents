import sys
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parents[2]))
from agent_runtime.business_ui import launch
SPEC = {"name":"Gross Margin Calculator","mode":"margin","input":"revenue,cost","example":"1000,600","task":"Explain gross margin and cost sensitivity.","category":"Business"}
if __name__ == "__main__":
    launch(SPEC)
