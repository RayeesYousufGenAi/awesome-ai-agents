import sys
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parents[2]))
from agent_runtime.ui import launch
SPEC = {"name":"Hospitality Exception Register","category":"Hospitality","task":"Review group reservation records using these fields: reservation ID, dates, room count, deposit status. Reference criteria: booking agreement and available capacity. Extract documented deviations into an exception register with source reference and unresolved questions. Cite supplied record identifiers, separate observations from assumptions, and do not invent missing evidence.","input":"Paste group reservation records (reservation ID, dates, room count, deposit status) and booking agreement and available capacity. Remove confidential data."}
if __name__ == "__main__":
    launch(SPEC)
