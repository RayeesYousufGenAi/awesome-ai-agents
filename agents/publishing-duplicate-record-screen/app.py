import sys
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parents[2]))
from agent_runtime.ui import launch
SPEC = {"name":"Publishing Duplicate Record Screen","category":"Publishing","task":"Review editorial submission records using these fields: submission ID, version, rights status, review stage. Reference criteria: editorial requirements and publication permissions. Identify possible duplicate records using supplied identifiers and relevant matching fields; do not automatically delete records. Cite supplied record identifiers, separate observations from assumptions, and do not invent missing evidence.","input":"Paste editorial submission records (submission ID, version, rights status, review stage) and editorial requirements and publication permissions. Remove confidential data."}
if __name__ == "__main__":
    launch(SPEC)
