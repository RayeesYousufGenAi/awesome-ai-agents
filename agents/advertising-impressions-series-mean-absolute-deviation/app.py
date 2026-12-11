from pathlib import Path
import sys
sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
from agent_runtime.series_ui import launch
SPEC = {"name":"Advertising Impressions Series Mean Absolute Deviation","task":"Calculate mean-absolute-deviation for ordered advertising-impressions numeric observations and explain the result without inventing evidence.","mode":"mean-absolute-deviation","example":"12, 15, 0, 18, 21"}
if __name__ == "__main__":
    launch(SPEC)
