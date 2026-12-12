import argparse
import json

def analyze(data):
    return sorted(k for k,v in data["current"].items() if k in data["baseline"] and v>data["baseline"][k]*(1+data["threshold"]))

def main():
    parser=argparse.ArgumentParser(description="CI job duration regression report")
    parser.add_argument("input")
    print(json.dumps(analyze(json.loads(parser.parse_args().input))))

if __name__=="__main__":
    main()
