import sys
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parents[2]))
from agent_runtime.ui import launch
SPEC = {"name":"Transport Duplicate Record Screen","category":"Transport","task":"Review freight consignment records using these fields: consignment ID, origin, destination, promised date. Reference criteria: shipping agreement and dispatch records. Identify possible duplicate records using supplied identifiers and relevant matching fields; do not automatically delete records. Cite supplied record identifiers, separate observations from assumptions, and do not invent missing evidence.","input":"Paste freight consignment records (consignment ID, origin, destination, promised date) and shipping agreement and dispatch records. Remove confidential data."}
if __name__ == "__main__":
    launch(SPEC)
