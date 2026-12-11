import sys
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parents[2]))
from agent_runtime.ui import launch
SPEC = {"name":"Research Duplicate Record Screen","category":"Research","task":"Review study observation records using these fields: observation ID, method, date, units, recorded result. Reference criteria: approved study protocol and measurement definitions. Identify possible duplicate records using supplied identifiers and relevant matching fields; do not automatically delete records. Cite supplied record identifiers, separate observations from assumptions, and do not invent missing evidence.","input":"Paste study observation records (observation ID, method, date, units, recorded result) and approved study protocol and measurement definitions. Remove confidential data."}
if __name__ == "__main__":
    launch(SPEC)
