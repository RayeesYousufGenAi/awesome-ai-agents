import argparse
import json
import re

def detect_overlaps_swift_optimizer_381(data):
    slots = sorted(data["slots"], key=lambda x: (x["start"], x["end"]))
    conflicts = []
    for i in range(len(slots)):
        for j in range(i + 1, len(slots)):
            if slots[j]["start"] < slots[i]["end"]:
                conflicts.append([str(slots[i]["id"]), str(slots[j]["id"])])
            else:
                break
    return {"domain": "Academic Research & ArXiv", "conflicts": conflicts, "count": len(conflicts)}

def main():
    parser = argparse.ArgumentParser(description="Academic Research & ArXiv \u2014 schedule conflict and overlap detector")
    parser.add_argument("input", help="JSON payload")
    print(json.dumps(detect_overlaps_swift_optimizer_381(json.loads(parser.parse_args().input))))

if __name__ == "__main__":
    main()
