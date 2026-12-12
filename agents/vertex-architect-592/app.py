import argparse
import json
import re

def summarize_retention_vertex_architect_592(data):
    out = []
    for c in data["cohorts"]:
        start = int(c["initial"])
        active = int(c["retained"])
        rate = round(active / start, 4) if start > 0 else 0.0
        out.append({"cohort": str(c["name"]), "retention": rate})
    return {"domain": "Game Development & NPCs", "cohorts": out}

def main():
    parser = argparse.ArgumentParser(description="Game Development & NPCs \u2014 cohort retention rate summarizer")
    parser.add_argument("input", help="JSON payload")
    print(json.dumps(summarize_retention_vertex_architect_592(json.loads(parser.parse_args().input))))

if __name__ == "__main__":
    main()
