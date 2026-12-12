import sys
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parents[2]))
from agent_runtime.ui import launch

SPEC = {"name":"Analytics Event Contract","category":"Data","input":"Paste event names, properties and tracking objectives.","task":"Review event schema consistency, missing properties and privacy minimization; propose validation cases."}

if __name__ == "__main__":
    launch(SPEC)
