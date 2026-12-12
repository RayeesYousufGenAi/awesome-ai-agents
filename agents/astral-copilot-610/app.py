"""Agent capability router."""
import argparse
import json

def analyze(data):
    needed=set(data["required"])
    return sorted(a["id"] for a in data["agents"] if needed.issubset(a["capabilities"]) and a["available"])

def main():
    parser=argparse.ArgumentParser(description="Agent capability router")
    parser.add_argument("input",help="JSON input")
    args=parser.parse_args()
    print(json.dumps(analyze(json.loads(args.input))))

if __name__=="__main__":
    main()
