import sys
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parents[2]))
from agent_runtime.ui import launch
SPEC = {"name":"Cloud Operations Date Sequence Check","category":"Cloud Operations","task":"Review cloud resource change records using these fields: resource ID, environment, change reference, owner. Reference criteria: approved change plan and resource policy. Check chronological ordering and flag dates that contradict documented event sequence. Cite supplied record identifiers, separate observations from assumptions, and do not invent missing evidence.","input":"Paste cloud resource change records (resource ID, environment, change reference, owner) and approved change plan and resource policy. Remove confidential data."}
if __name__ == "__main__":
    launch(SPEC)
