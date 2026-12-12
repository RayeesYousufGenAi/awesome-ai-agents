import sys
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parents[2]))
from agent_runtime.business_ui import launch
SPEC = {"name":"Conversion Funnel Calculator","mode":"funnel","input":"visitors,leads,orders","example":"1000,100,20","task":"Explain funnel conversion and drop-off.","category":"Business"}
if __name__ == "__main__":
    launch(SPEC)
