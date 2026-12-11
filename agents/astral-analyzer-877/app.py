"""Video storage estimator."""
import argparse
import json

def analyze(data):
    return sum(c["seconds"]*c["mbps"]/8 for c in data["clips"])

def main():
    parser=argparse.ArgumentParser(description="Video storage estimator")
    parser.add_argument("input",help="JSON input")
    args=parser.parse_args()
    print(json.dumps(analyze(json.loads(args.input))))

if __name__=="__main__":
    main()
