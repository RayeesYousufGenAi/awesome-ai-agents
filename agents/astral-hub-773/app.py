"""Robot waypoint travel distance."""
import argparse
import json

def analyze(data):
    import math
    p=data["points"]
    return sum(math.dist(a,b) for a,b in zip(p,p[1:]))

def main():
    parser=argparse.ArgumentParser(description="Robot waypoint travel distance")
    parser.add_argument("input",help="JSON input")
    args=parser.parse_args()
    print(json.dumps(analyze(json.loads(args.input))))

if __name__=="__main__":
    main()
