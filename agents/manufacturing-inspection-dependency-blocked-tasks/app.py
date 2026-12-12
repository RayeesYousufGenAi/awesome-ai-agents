from pathlib import Path
import sys
sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
from agent_runtime.graph_ui import launch
SPEC = {"name":"Manufacturing Inspection Dependency Blocked Tasks","task":"Analyze manufacturing-inspection task dependencies using blocked-tasks; explain the computed findings without inventing evidence.","mode":"blocked-tasks","example":"[{\"id\":\"prepare\",\"depends\":[],\"duration\":2},{\"id\":\"review\",\"depends\":[\"prepare\"],\"duration\":3},{\"id\":\"finish\",\"depends\":[\"review\"],\"duration\":1}]"}
if __name__ == "__main__":
    launch(SPEC)
