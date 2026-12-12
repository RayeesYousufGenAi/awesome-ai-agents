import sys
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parents[2]))
from agent_runtime.operations_ui import launch
SPEC = {"name":"Recruitment Funnel Metrics","mode":"funnel","input":"applications,interviews,hires","example":"100,20,5","task":"Interpret aggregate recruiting conversion rates, without evaluating individual candidates.","category":"Operations"}
if __name__ == "__main__":
    launch(SPEC)
