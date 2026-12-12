import argparse
import json

def analyze(data):
    return {r["site"]:r["kwh"]/r["output"] for r in data["sites"] if r["output"]>0}

def main():
    parser=argparse.ArgumentParser(description="Energy intensity comparison")
    parser.add_argument("input")
    print(json.dumps(analyze(json.loads(parser.parse_args().input))))

if __name__=="__main__":
    main()
