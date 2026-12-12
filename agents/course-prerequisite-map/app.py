import sys
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parents[2]))
from agent_runtime.ui import launch
SPEC = {"name":"Course Prerequisite Map","category":"Education","task":"Map supplied course topics to prerequisites and identify sequencing gaps.","input":"Paste relevant records, constraints and evidence. Remove confidential data."}
if __name__ == "__main__":
    launch(SPEC)
