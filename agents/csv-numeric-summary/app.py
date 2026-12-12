import sys
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parents[2]))
from agent_runtime.tabular_ui import launch
SPEC = {"name":"CSV Numeric Summary","category":"Data","mode":"numeric","task":"Paste CSV with numeric columns. Interpret descriptive statistics without inferring causation.","input":"Paste CSV with a header"}
if __name__ == "__main__":
    launch(SPEC)
