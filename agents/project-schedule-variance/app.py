import sys
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parents[2]))
from agent_runtime.operations_ui import launch
SPEC = {"name":"Project Schedule Variance","mode":"variance","input":"planned_days,actual_days","example":"20,25","task":"Explain schedule variance and recovery options.","category":"Operations"}
if __name__ == "__main__":
    launch(SPEC)
