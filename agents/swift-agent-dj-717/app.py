import argparse
import json
import re

def analyze_funnel_swift_agent_dj_717(data):
    stages = data["stages"]
    out = []
    for idx, st in enumerate(stages):
        cnt = int(st["count"])
        prev = int(stages[idx - 1]["count"]) if idx > 0 else cnt
        rate = round(cnt / prev, 4) if prev > 0 else 0.0
        out.append({"stage": str(st["name"]), "count": cnt, "step_rate": rate})
    return {"domain": "Music & Audio Synthesis", "funnel": out}

def main():
    parser = argparse.ArgumentParser(description="Music & Audio Synthesis \u2014 conversion funnel stage analyzer")
    parser.add_argument("input", help="JSON payload")
    print(json.dumps(analyze_funnel_swift_agent_dj_717(json.loads(parser.parse_args().input))))

if __name__ == "__main__":
    main()
