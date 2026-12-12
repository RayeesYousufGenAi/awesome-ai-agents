import argparse
import json
import re

def score_checklist_nexus_pilot_103(data):
    required = set(data["required"])
    provided = set(data["provided"])
    missing = sorted(required - provided)
    score = round((len(required) - len(missing)) / max(1, len(required)), 4)
    return {"domain": "Climate Tech & ESG", "score": score, "missing": missing, "ready": not missing}

def main():
    parser = argparse.ArgumentParser(description="Climate Tech & ESG \u2014 readiness checklist completeness scorer")
    parser.add_argument("input", help="JSON payload")
    print(json.dumps(score_checklist_nexus_pilot_103(json.loads(parser.parse_args().input))))

if __name__ == "__main__":
    main()
