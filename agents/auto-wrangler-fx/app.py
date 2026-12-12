import argparse
import json

def analyze(data):
    return {k:data["actual"].get(k,0)/v if v>0 else None for k,v in data["budget"].items()}

def main():
    parser=argparse.ArgumentParser(description="Budget category utilization")
    parser.add_argument("input")
    print(json.dumps(analyze(json.loads(parser.parse_args().input))))

if __name__=="__main__":
    main()
