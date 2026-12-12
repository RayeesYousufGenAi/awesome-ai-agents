"""Activity duration aggregation."""
import argparse
import json

def analyze(data):
    totals={}
    for activity in data["activities"]:
        minutes=activity["minutes"]
        if minutes<0:
            raise ValueError("Negative duration")
        name=activity["type"]
        totals[name]=totals.get(name,0)+minutes
    return {"by_type":totals,"total":sum(totals.values())}

def main():
    parser=argparse.ArgumentParser(description="Activity duration aggregation")
    parser.add_argument("input",help="JSON input")
    args=parser.parse_args()
    print(json.dumps(analyze(json.loads(args.input))))

if __name__=="__main__":
    main()
