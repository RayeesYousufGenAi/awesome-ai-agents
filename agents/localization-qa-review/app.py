import sys
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parents[2]))
from agent_runtime.ui import launch

SPEC = {"name":"Localization QA Review","category":"Content","input":"Paste source and translated strings with locale constraints.","task":"Check placeholders, units, truncation risks and meaning consistency; flag uncertain translations."}

if __name__ == "__main__":
    launch(SPEC)
