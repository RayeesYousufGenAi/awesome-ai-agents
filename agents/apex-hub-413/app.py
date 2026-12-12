"""Video timeline gap analyzer."""
import argparse
import json

def analyze(data):
    end = 0
    gaps = []
    for start, stop in sorted(data["clips"]):
        if start<0 or stop<start:
            raise ValueError("Invalid clip")
        if start>end:
            gaps.append([end,start])
        end=max(end,stop)
    return {"duration":end,"gaps":gaps}

def main():
    parser=argparse.ArgumentParser(description="Video timeline gap analyzer")
    parser.add_argument("input",help="JSON input")
    args=parser.parse_args()
    print(json.dumps(analyze(json.loads(args.input))))

if __name__=="__main__":
    main()
