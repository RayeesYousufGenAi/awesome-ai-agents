"""Emissions inventory calculator."""
import argparse
import json

def analyze(data):
    totals={}
    for row in data["activities"]:
        if row["quantity"]<0 or row["factor"]<0:
            raise ValueError("Negative activity or factor")
        scope=row["scope"]
        totals[scope]=totals.get(scope,0)+row["quantity"]*row["factor"]
    return {k:round(v,6) for k,v in totals.items()}

def main():
    parser=argparse.ArgumentParser(description="Emissions inventory calculator")
    parser.add_argument("input",help="JSON input")
    args=parser.parse_args()
    print(json.dumps(analyze(json.loads(args.input))))

if __name__=="__main__":
    main()
