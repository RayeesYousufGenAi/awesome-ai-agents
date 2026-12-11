import sys
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parents[2]))
from agent_runtime.ui import launch
SPEC = {"name":"IT Assets Duplicate Record Screen","category":"IT Assets","task":"Review equipment assignment records using these fields: asset tag, custodian, assignment date, return status. Reference criteria: approved asset register and custody policy. Identify possible duplicate records using supplied identifiers and relevant matching fields; do not automatically delete records. Cite supplied record identifiers, separate observations from assumptions, and do not invent missing evidence.","input":"Paste equipment assignment records (asset tag, custodian, assignment date, return status) and approved asset register and custody policy. Remove confidential data."}
if __name__ == "__main__":
    launch(SPEC)
