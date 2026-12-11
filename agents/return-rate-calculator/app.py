import sys
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parents[2]))
from agent_runtime.business_ui import launch
SPEC = {"name":"Return Rate Calculator","mode":"returns","input":"returned,sold","example":"5,100","task":"Explain observed return rate without assuming causes.","category":"Business"}
if __name__ == "__main__":
    launch(SPEC)
