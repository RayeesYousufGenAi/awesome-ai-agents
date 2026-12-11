import sys
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parents[2]))
from agent_runtime.ui import launch
SPEC = {"name":"Restaurant Menu Allergen Review","category":"Hospitality","task":"Compare supplied ingredient lists with declared allergens; flag unknowns for qualified verification.","input":"Paste relevant records, requirements and evidence. Remove confidential data."}
if __name__ == "__main__":
    launch(SPEC)
