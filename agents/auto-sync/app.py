import argparse
import json

def analyze(data):
    return sorted(set(data["references"])-set(data["exhibits"]))

def main():
    parser=argparse.ArgumentParser(description="Legal document exhibit reference audit")
    parser.add_argument("input")
    print(json.dumps(analyze(json.loads(parser.parse_args().input))))

if __name__=="__main__":
    main()
