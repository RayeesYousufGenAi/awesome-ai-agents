import argparse
import json

def analyze(data):
    from collections import Counter
    return dict(Counter(x["status"] for x in data["appointments"]))

def main():
    parser=argparse.ArgumentParser(description="Clinic appointment attendance report")
    parser.add_argument("input")
    print(json.dumps(analyze(json.loads(parser.parse_args().input))))

if __name__=="__main__":
    main()
