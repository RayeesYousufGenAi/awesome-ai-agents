import sys
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parents[2]))
from agent_runtime.tabular_ui import launch
SPEC = {"name":"CSV Null Profile","category":"Data","mode":"nulls","task":"Paste CSV with a header. Identify missing fields and recommend data quality checks.","input":"Paste CSV with a header"}
if __name__ == "__main__":
    launch(SPEC)
