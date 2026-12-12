import sys
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parents[2]))
from agent_runtime.ui import launch
SPEC = {"name":"Customer Success Duplicate Record Screen","category":"Customer Success","task":"Review customer onboarding milestone records using these fields: account reference, milestone, owner, due date. Reference criteria: agreed onboarding plan and completion evidence. Identify possible duplicate records using supplied identifiers and relevant matching fields; do not automatically delete records. Cite supplied record identifiers, separate observations from assumptions, and do not invent missing evidence.","input":"Paste customer onboarding milestone records (account reference, milestone, owner, due date) and agreed onboarding plan and completion evidence. Remove confidential data."}
if __name__ == "__main__":
    launch(SPEC)
