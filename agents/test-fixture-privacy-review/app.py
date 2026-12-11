import sys
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parents[2]))
from agent_runtime.ui import launch

SPEC = {"name":"Test Fixture Privacy Review","category":"Security","input":"Paste synthetic fixture examples and data classification rules.","task":"Flag potential personal data and secrets, recommend synthetic replacements and validation checks."}

if __name__ == "__main__":
    launch(SPEC)
