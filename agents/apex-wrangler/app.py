"""Assessment item difficulty report."""
import argparse
import json

def analyze(data):
    rows=data["answers"]
    if not rows:
        return []
    width=len(rows[0])
    if any(len(r)!=width or any(v not in (0,1) for v in r) for r in rows):
        raise ValueError("Expected rectangular binary scores")
    return [round(sum(r[i] for r in rows)/len(rows),6) for i in range(width)]

def main():
    parser=argparse.ArgumentParser(description="Assessment item difficulty report")
    parser.add_argument("input",help="JSON input")
    args=parser.parse_args()
    print(json.dumps(analyze(json.loads(args.input))))

if __name__=="__main__":
    main()
