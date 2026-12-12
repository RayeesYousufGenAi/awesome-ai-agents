import sys
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parents[2]))
from agent_runtime.ui import launch

SPEC = {"name":"Website Accessibility Review","category":"Web","input":"Paste HTML snippets and observed accessibility issues.","task":"Identify likely accessibility defects, propose code changes and manual verification steps; do not claim conformance."}

if __name__ == "__main__":
    launch(SPEC)
