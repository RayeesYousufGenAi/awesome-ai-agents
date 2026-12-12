from pathlib import Path
import sys
sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
from agent_runtime.series_ui import launch
SPEC = {"name":"Manufacturing Defects Series Population Variance","task":"Calculate population-variance for ordered manufacturing-defects numeric observations and explain the result without inventing evidence.","mode":"population-variance","example":"12, 15, 0, 18, 21"}
if __name__ == "__main__":
    launch(SPEC)
