"""Audio resampling length estimator."""
import argparse
import json

def analyze(data):
    a,b=data["source_rate"],data["target_rate"]
    if min(a,b)<=0: raise ValueError("Invalid sample rate")
    return round(data["samples"]*b/a)

def main():
    parser=argparse.ArgumentParser(description="Audio resampling length estimator")
    parser.add_argument("input",help="JSON input")
    args=parser.parse_args()
    print(json.dumps(analyze(json.loads(args.input))))

if __name__=="__main__":
    main()
