import sys
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parents[2]))
from agent_runtime.ui import launch
SPEC = {"name":"Education Duplicate Record Screen","category":"Education","task":"Review course enrollment record records using these fields: course ID, enrollment date, completion status, assessment evidence. Reference criteria: course completion and enrollment rules. Identify possible duplicate records using supplied identifiers and relevant matching fields; do not automatically delete records. Cite supplied record identifiers, separate observations from assumptions, and do not invent missing evidence.","input":"Paste course enrollment record records (course ID, enrollment date, completion status, assessment evidence) and course completion and enrollment rules. Remove confidential data."}
if __name__ == "__main__":
    launch(SPEC)
