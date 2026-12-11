"""Furniture area occupancy ratio."""
import argparse
import json

def analyze(data):
    area=data["room_area"]
    if area<=0: raise ValueError("Invalid room area")
    return sum(x*y for x,y in data["footprints"])/area

def main():
    parser=argparse.ArgumentParser(description="Furniture area occupancy ratio")
    parser.add_argument("input",help="JSON input")
    args=parser.parse_args()
    print(json.dumps(analyze(json.loads(args.input))))

if __name__=="__main__":
    main()
