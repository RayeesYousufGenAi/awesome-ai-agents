from pathlib import Path
import sys
sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
from agent_runtime.set_compare_ui import launch
SPEC = {"name":"Manufacturing Requirement Set Symmetric Difference","task":"Compute symmetric-difference comparing two manufacturing requirement collections; explain exact findings without inventing evidence.","mode":"symmetric-difference","example":"{\"left\":[\"alpha\",\"beta\",\"beta\"],\"right\":[\"beta\",\"gamma\"]}"}
if __name__ == "__main__":
    launch(SPEC)
