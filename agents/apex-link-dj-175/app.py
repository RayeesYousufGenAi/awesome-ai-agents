"""Beat grid timing analyzer."""
import argparse
import json

def analyze(data):
    bpm=data["bpm"]
    if bpm<=0:
        raise ValueError("BPM must be positive")
    period=60/bpm
    return [round(t-round(t/period)*period,6) for t in data["onsets"]]

def main():
    parser=argparse.ArgumentParser(description="Beat grid timing analyzer")
    parser.add_argument("input",help="JSON input")
    args=parser.parse_args()
    print(json.dumps(analyze(json.loads(args.input))))

if __name__=="__main__":
    main()
