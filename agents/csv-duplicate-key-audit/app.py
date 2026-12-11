import sys
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parents[2]))
from agent_runtime.tabular_ui import launch
SPEC = {"name":"CSV Duplicate Key Audit","category":"Data","mode":"duplicates","task":"Paste CSV with the identifier in the first column. Review duplicate keys and propose reconciliation.","input":"Paste CSV with a header"}
if __name__ == "__main__":
    launch(SPEC)
