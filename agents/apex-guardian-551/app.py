"""Room layout collision checker."""
import argparse
import json

def analyze(data):
    rooms = data["rectangles"]
    if any(r[2]<=0 or r[3]<=0 for r in rooms):
        raise ValueError("Dimensions must be positive")
    return [[i,j] for i,(x,y,w,h) in enumerate(rooms) for j,(u,v,s,t) in enumerate(rooms) if j>i and x<u+s and u<x+w and y<v+t and v<y+h]

def main():
    parser=argparse.ArgumentParser(description="Room layout collision checker")
    parser.add_argument("input",help="JSON input")
    args=parser.parse_args()
    print(json.dumps(analyze(json.loads(args.input))))

if __name__=="__main__":
    main()
