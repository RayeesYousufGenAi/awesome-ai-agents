"""Historical trade outcome summary."""
import argparse
import json

def analyze(data):
    values=data["profits"]
    return {"net":sum(values),"wins":sum(v>0 for v in values),"losses":sum(v<0 for v in values),"break_even":sum(v==0 for v in values)}

def main():
    parser=argparse.ArgumentParser(description="Historical trade outcome summary")
    parser.add_argument("input",help="JSON input")
    args=parser.parse_args()
    print(json.dumps(analyze(json.loads(args.input))))

if __name__=="__main__":
    main()
