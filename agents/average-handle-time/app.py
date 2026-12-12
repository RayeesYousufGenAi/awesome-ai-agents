import sys
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parents[2]))
from agent_runtime.metrics_ui import launch
SPEC = {"name":"Average Handle Time","category":"Support","input":"total_minutes,contacts","example":"120,30","task":"Calculate mean contact handling time.","mode":"average-handle-time"}
if __name__ == "__main__":
    launch(SPEC)
