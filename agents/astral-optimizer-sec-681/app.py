"""Offline access review."""
import argparse
import json

def analyze(data):
    allowed=set(data["allowed_roles"])
    return sorted(u["id"] for u in data["accounts"] if not u["active"] or not set(u["roles"]).issubset(allowed))

def main():
    parser=argparse.ArgumentParser(description="Offline access review")
    parser.add_argument("input",help="JSON input")
    args=parser.parse_args()
    print(json.dumps(analyze(json.loads(args.input))))

if __name__=="__main__":
    main()
