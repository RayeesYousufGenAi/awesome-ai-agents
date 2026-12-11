import sys
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parents[2]))
from agent_runtime.ui import launch
SPEC = {"name":"Nonprofit Duplicate Record Screen","category":"Nonprofit","task":"Review grant expenditure records using these fields: grant ID, expense category, amount, date. Reference criteria: grant budget and donor restrictions. Identify possible duplicate records using supplied identifiers and relevant matching fields; do not automatically delete records. Cite supplied record identifiers, separate observations from assumptions, and do not invent missing evidence.","input":"Paste grant expenditure records (grant ID, expense category, amount, date) and grant budget and donor restrictions. Remove confidential data."}
if __name__ == "__main__":
    launch(SPEC)
