import sys
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parents[2]))
from agent_runtime.ui import launch
SPEC = {"name":"HR Operations Duplicate Record Screen","category":"HR Operations","task":"Review employee equipment handover records using these fields: asset ID, handover date, acknowledgment, return status. Reference criteria: asset policy and authorized handover checklist. Identify possible duplicate records using supplied identifiers and relevant matching fields; do not automatically delete records. Cite supplied record identifiers, separate observations from assumptions, and do not invent missing evidence.","input":"Paste employee equipment handover records (asset ID, handover date, acknowledgment, return status) and asset policy and authorized handover checklist. Remove confidential data."}
if __name__ == "__main__":
    launch(SPEC)
