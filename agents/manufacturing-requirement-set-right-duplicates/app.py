from pathlib import Path
import sys
sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
from agent_runtime.set_compare_ui import launch
SPEC = {"name":"Manufacturing Requirement Set Right Duplicates","task":"Compute right-duplicates comparing two manufacturing requirement collections; explain exact findings without inventing evidence.","mode":"right-duplicates","example":"{\"left\":[\"alpha\",\"beta\",\"beta\"],\"right\":[\"beta\",\"gamma\"]}"}
if __name__ == "__main__":
    launch(SPEC)
