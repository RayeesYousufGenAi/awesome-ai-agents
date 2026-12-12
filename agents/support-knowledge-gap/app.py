import sys
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parents[2]))
from agent_runtime.ui import launch

SPEC = {"name":"Support Knowledge Gap","category":"Support","input":"Paste anonymized ticket themes and knowledge base index.","task":"Map recurring issues to existing articles and prioritize missing troubleshooting documentation."}

if __name__ == "__main__":
    launch(SPEC)
