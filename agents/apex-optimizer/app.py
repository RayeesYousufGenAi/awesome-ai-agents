"""Workforce shift coverage gap."""
import argparse
import json

def analyze(data):
    result=[]
    for hour,needed in enumerate(data["required"]):
        available=sum(start<=hour<end for start,end in data["shifts"])
        result.append(max(0,needed-available))
    return result

def main():
    parser=argparse.ArgumentParser(description="Workforce shift coverage gap")
    parser.add_argument("input",help="JSON input")
    args=parser.parse_args()
    print(json.dumps(analyze(json.loads(args.input))))

if __name__=="__main__":
    main()
