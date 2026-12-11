import sys
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parents[2]))
from agent_runtime.business_ui import launch
SPEC = {"name":"Break-even Calculator","mode":"break_even","input":"fixed_cost,price,unit_cost","example":"1000,50,30","task":"Explain break-even volume and assumptions.","category":"Business"}
if __name__ == "__main__":
    launch(SPEC)
