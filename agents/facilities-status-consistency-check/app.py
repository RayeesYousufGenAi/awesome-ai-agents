import sys
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parents[2]))
from agent_runtime.ui import launch
SPEC = {"name":"Facilities Status Consistency Check","category":"Facilities","task":"Review maintenance work order records using these fields: asset, reported issue, priority, completion date. Reference criteria: maintenance standards and inspection evidence. Compare recorded status with documented completion evidence and flag contradictions. Cite supplied record identifiers, separate observations from assumptions, and do not invent missing evidence.","input":"Paste maintenance work order records (asset, reported issue, priority, completion date) and maintenance standards and inspection evidence. Remove confidential data."}
if __name__ == "__main__":
    launch(SPEC)
