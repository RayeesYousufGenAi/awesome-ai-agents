import sys
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parents[2]))
from agent_runtime.metrics_ui import launch
SPEC = {"name":"Quick Ratio Calculator","category":"Finance","input":"cash,receivables,current_liabilities","example":"1000,2000,1500","task":"Calculate quick ratio from liquid assets.","mode":"quick-ratio-calculator"}
if __name__ == "__main__":
    launch(SPEC)
