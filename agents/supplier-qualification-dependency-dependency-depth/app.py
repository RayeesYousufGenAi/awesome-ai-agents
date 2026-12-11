from pathlib import Path
import sys
sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
from agent_runtime.graph_ui import launch
SPEC = {"name":"Supplier Qualification Dependency Dependency Depth","task":"Analyze supplier-qualification task dependencies using dependency-depth; explain the computed findings without inventing evidence.","mode":"dependency-depth","example":"[{\"id\":\"prepare\",\"depends\":[],\"duration\":2},{\"id\":\"review\",\"depends\":[\"prepare\"],\"duration\":3},{\"id\":\"finish\",\"depends\":[\"review\"],\"duration\":1}]"}
if __name__ == "__main__":
    launch(SPEC)
