from pathlib import Path
import sys
sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
from agent_runtime.categorical_ui import launch
SPEC = {"name":"Appointment Categorical Top Three Share","task":"Compute top-three-share for appointment categorical observations; explain findings without inventing evidence.","mode":"top-three-share","example":"pending\ncomplete\npending\nreview"}
if __name__ == "__main__":
    launch(SPEC)
