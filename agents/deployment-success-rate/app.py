import sys
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parents[2]))
from agent_runtime.operations_ui import launch
SPEC = {"name":"Deployment Success Rate","mode":"ratio","input":"successful,total_deployments","example":"19,20","task":"Explain deployment reliability and measurement limitations.","category":"Operations"}
if __name__ == "__main__":
    launch(SPEC)
