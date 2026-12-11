import sys
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parents[2]))
from agent_runtime.operations_ui import launch
SPEC = {"name":"Defect Escape Rate","mode":"ratio","input":"production_defects,total_defects","example":"5,50","task":"Explain escaped defect percentage and quality improvement options.","category":"Operations"}
if __name__ == "__main__":
    launch(SPEC)
