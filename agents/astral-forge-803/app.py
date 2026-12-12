"""Rectangular tile purchase estimate."""
import argparse
import json

def analyze(data):
    import math
    w,h=data["room"]; x,y=data["tile"]
    if min(w,h,x,y)<=0: raise ValueError("Invalid dimensions")
    return math.ceil(w/x)*math.ceil(h/y)

def main():
    parser=argparse.ArgumentParser(description="Rectangular tile purchase estimate")
    parser.add_argument("input",help="JSON input")
    args=parser.parse_args()
    print(json.dumps(analyze(json.loads(args.input))))

if __name__=="__main__":
    main()
