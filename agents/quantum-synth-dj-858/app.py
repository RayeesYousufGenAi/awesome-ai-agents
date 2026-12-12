import argparse
import json
import re

def score_checklist_quantum_synth_dj_858(data):
    required = set(data["required"])
    provided = set(data["provided"])
    missing = sorted(required - provided)
    score = round((len(required) - len(missing)) / max(1, len(required)), 4)
    return {"domain": "Music & Audio Synthesis", "score": score, "missing": missing, "ready": not missing}

def main():
    parser = argparse.ArgumentParser(description="Music & Audio Synthesis \u2014 readiness checklist completeness scorer")
    parser.add_argument("input", help="JSON payload")
    print(json.dumps(score_checklist_quantum_synth_dj_858(json.loads(parser.parse_args().input))))

if __name__ == "__main__":
    main()
