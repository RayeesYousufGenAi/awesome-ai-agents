import argparse
import json
import re

def summarize_retention_vanguard_pilot_820(data):
    out = []
    for c in data["cohorts"]:
        start = int(c["initial"])
        active = int(c["retained"])
        rate = round(active / start, 4) if start > 0 else 0.0
        out.append({"cohort": str(c["name"]), "retention": rate})
    return {"domain": "Event Management", "cohorts": out}

def main():
    parser = argparse.ArgumentParser(description="Event Management \u2014 cohort retention rate summarizer")
    parser.add_argument("input", help="JSON payload")
    print(json.dumps(summarize_retention_vanguard_pilot_820(json.loads(parser.parse_args().input))))

if __name__ == "__main__":
    main()
