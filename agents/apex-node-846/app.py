"""Sensor median deviation detector."""
import argparse
import json

def analyze(data):
    from statistics import median
    values=data["values"]
    if not values or data["threshold"]<0:
        raise ValueError("Invalid sensor input")
    center=median(values)
    return [i for i,v in enumerate(values) if abs(v-center)>data["threshold"]]

def main():
    parser=argparse.ArgumentParser(description="Sensor median deviation detector")
    parser.add_argument("input",help="JSON input")
    args=parser.parse_args()
    print(json.dumps(analyze(json.loads(args.input))))

if __name__=="__main__":
    main()
