import sys
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parents[2]))
from agent_runtime.ui import launch
SPEC = {"name":"Software Licenses Handover Readiness Check","category":"Software Licenses","task":"Review license allocation records using these fields: product, seat count, assigned users, expiry. Reference criteria: purchased entitlements and renewal terms. Identify missing prerequisites and outstanding responsibilities before handover. Cite supplied record identifiers, separate observations from assumptions, and do not invent missing evidence.","input":"Paste license allocation records (product, seat count, assigned users, expiry) and purchased entitlements and renewal terms. Remove confidential data."}
if __name__ == "__main__":
    launch(SPEC)
