"""Workout calendar conflict checker."""
import argparse
import json

def analyze(data):
    sessions=sorted(data["sessions"],key=lambda s:(s["day"],s["start"]))
    conflicts=[]
    for i,a in enumerate(sessions):
        if not 0<=a["start"]<a["end"]<=1440:
            raise ValueError("Invalid session time")
        for b in sessions[i+1:]:
            if a["day"]!=b["day"] or b["start"]>=a["end"]:
                break
            conflicts.append([a["id"],b["id"]])
    return conflicts

def main():
    parser=argparse.ArgumentParser(description="Workout calendar conflict checker")
    parser.add_argument("input",help="JSON input")
    args=parser.parse_args()
    print(json.dumps(analyze(json.loads(args.input))))

if __name__=="__main__":
    main()
