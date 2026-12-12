import argparse
import json

def analyze(data):
    start=max(x[0] for x in data["windows"])
    end=min(x[1] for x in data["windows"])
    return [start,end] if start<end else None

def main():
    parser=argparse.ArgumentParser(description="Observation visibility window intersection")
    parser.add_argument("input")
    print(json.dumps(analyze(json.loads(parser.parse_args().input))))

if __name__=="__main__":
    main()
