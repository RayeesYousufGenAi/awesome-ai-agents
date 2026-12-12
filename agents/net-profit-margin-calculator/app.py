import sys
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parents[2]))
from agent_runtime.metrics_ui import launch
SPEC = {"name":"Net Profit Margin Calculator","category":"Finance","input":"revenue,total_cost","example":"1000,800","task":"Calculate net profit margin percentage.","mode":"net-profit-margin-calculator"}
if __name__ == "__main__":
    launch(SPEC)
