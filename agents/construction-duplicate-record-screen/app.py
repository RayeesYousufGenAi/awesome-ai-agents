import sys
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parents[2]))
from agent_runtime.ui import launch
SPEC = {"name":"Construction Duplicate Record Screen","category":"Construction","task":"Review inspection request records using these fields: request ID, location, specification reference, inspection date. Reference criteria: approved inspection plan and drawing revisions. Identify possible duplicate records using supplied identifiers and relevant matching fields; do not automatically delete records. Cite supplied record identifiers, separate observations from assumptions, and do not invent missing evidence.","input":"Paste inspection request records (request ID, location, specification reference, inspection date) and approved inspection plan and drawing revisions. Remove confidential data."}
if __name__ == "__main__":
    launch(SPEC)
