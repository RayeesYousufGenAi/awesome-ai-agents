import sys
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parents[2]))
from agent_runtime.ui import launch
SPEC = {"name":"Facilities Audit Sample Plan","category":"Facilities","task":"Review maintenance work order records using these fields: asset, reported issue, priority, completion date. Reference criteria: maintenance standards and inspection evidence. Propose a transparent manual audit sample using supplied record population and risk criteria; state coverage limitations. Cite supplied record identifiers, separate observations from assumptions, and do not invent missing evidence.","input":"Paste maintenance work order records (asset, reported issue, priority, completion date) and maintenance standards and inspection evidence. Remove confidential data."}
if __name__ == "__main__":
    launch(SPEC)
