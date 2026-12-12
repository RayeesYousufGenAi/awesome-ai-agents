"""CRM normalized email duplicate grouping."""
import argparse
import json

def analyze(data):
    groups={}
    for row in data["contacts"]:
        key=row.get("email","").strip().casefold()
        if key:
            groups.setdefault(key,[]).append(row["id"])
    return {k:v for k,v in groups.items() if len(v)>1}

def main():
    parser=argparse.ArgumentParser(description="CRM normalized email duplicate grouping")
    parser.add_argument("input",help="JSON input")
    args=parser.parse_args()
    print(json.dumps(analyze(json.loads(args.input))))

if __name__=="__main__":
    main()
