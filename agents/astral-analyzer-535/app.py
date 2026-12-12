"""Transport emissions route comparison."""
import argparse
import json

def analyze(data):
    return sorted([{"id":r["id"],"emissions":sum(s["km"]*s["factor"] for s in r["segments"])} for r in data["routes"]],key=lambda r:r["emissions"])

def main():
    parser=argparse.ArgumentParser(description="Transport emissions route comparison")
    parser.add_argument("input",help="JSON input")
    args=parser.parse_args()
    print(json.dumps(analyze(json.loads(args.input))))

if __name__=="__main__":
    main()
