"""Equipment threshold trend projection."""
import argparse
import json

def analyze(data):
    readings=data["readings"]
    if len(readings)<2:
        raise ValueError("At least two readings required")
    rate=(readings[-1]-readings[0])/(len(readings)-1)
    remaining=data["limit"]-readings[-1]
    return {"rate":rate,"steps":0 if remaining<=0 else (remaining/rate if rate>0 else None)}

def main():
    parser=argparse.ArgumentParser(description="Equipment threshold trend projection")
    parser.add_argument("input",help="JSON input")
    args=parser.parse_args()
    print(json.dumps(analyze(json.loads(args.input))))

if __name__=="__main__":
    main()
