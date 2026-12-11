"""Interior finish material estimator."""
import argparse
import json

def analyze(data):
    return sum(r["width"]*r["height"]-r.get("openings",0) for r in data["walls"])

def main():
    parser=argparse.ArgumentParser(description="Interior finish material estimator")
    parser.add_argument("input",help="JSON input")
    args=parser.parse_args()
    print(json.dumps(analyze(json.loads(args.input))))

if __name__=="__main__":
    main()
