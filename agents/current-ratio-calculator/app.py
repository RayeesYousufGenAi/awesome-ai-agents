import sys
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parents[2]))
from agent_runtime.metrics_ui import launch
SPEC = {"name":"Current Ratio Calculator","category":"Finance","input":"current_assets,current_liabilities","example":"5000,2500","task":"Calculate current ratio.","mode":"current-ratio-calculator"}
if __name__ == "__main__":
    launch(SPEC)
