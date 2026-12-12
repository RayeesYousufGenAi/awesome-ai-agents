import sys
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parents[2]))
from agent_runtime.ui import launch

SPEC = {"name":"CSV Schema Drift","category":"Data","input":"Paste two CSV headers and sample rows.","task":"Compare column names, inferred types and missing fields; propose a backward-compatible migration."}

if __name__ == "__main__":
    launch(SPEC)
