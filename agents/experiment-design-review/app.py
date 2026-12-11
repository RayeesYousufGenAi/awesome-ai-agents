import sys
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parents[2]))
from agent_runtime.ui import launch

SPEC = {"name":"Experiment Design Review","category":"Research","input":"Paste hypothesis, metrics, sample and constraints.","task":"Identify confounders, propose measurement plan and stopping rules; distinguish assumptions from evidence."}

if __name__ == "__main__":
    launch(SPEC)
