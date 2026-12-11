"""CRM weighted pipeline value."""
import argparse
import json

def analyze(data):
    result={}
    for d in data["deals"]:
        p=d["probability"]
        if not 0<=p<=1: raise ValueError("Invalid probability")
        result[d["stage"]]=result.get(d["stage"],0)+d["value"]*p
    return result

def main():
    parser=argparse.ArgumentParser(description="CRM weighted pipeline value")
    parser.add_argument("input",help="JSON input")
    args=parser.parse_args()
    print(json.dumps(analyze(json.loads(args.input))))

if __name__=="__main__":
    main()
