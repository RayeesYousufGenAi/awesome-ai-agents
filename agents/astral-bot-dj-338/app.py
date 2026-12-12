"""Audio crossfade envelope."""
import argparse
import json

def analyze(data):
    n=data["frames"]
    if n<2: raise ValueError("Need two frames")
    return [[round(1-i/(n-1),6),round(i/(n-1),6)] for i in range(n)]

def main():
    parser=argparse.ArgumentParser(description="Audio crossfade envelope")
    parser.add_argument("input",help="JSON input")
    args=parser.parse_args()
    print(json.dumps(analyze(json.loads(args.input))))

if __name__=="__main__":
    main()
