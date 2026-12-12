import sys
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parents[2]))
from agent_runtime.ui import launch
SPEC = {"name":"Procurement Audit Sample Plan","category":"Procurement","task":"Review supplier quotation records using these fields: supplier reference, item, quantity, unit price, validity. Reference criteria: approved specification and procurement policy. Propose a transparent manual audit sample using supplied record population and risk criteria; state coverage limitations. Cite supplied record identifiers, separate observations from assumptions, and do not invent missing evidence.","input":"Paste supplier quotation records (supplier reference, item, quantity, unit price, validity) and approved specification and procurement policy. Remove confidential data."}
if __name__ == "__main__":
    launch(SPEC)
