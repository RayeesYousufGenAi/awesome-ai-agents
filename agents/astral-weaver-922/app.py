import argparse
import json

def analyze(data):
    actual={frozenset(pair) for pair in data["adjacent"]}
    return [pair for pair in data["required"] if frozenset(pair) not in actual]

def main():
    parser=argparse.ArgumentParser(description="Room adjacency requirement checker")
    parser.add_argument("input")
    print(json.dumps(analyze(json.loads(parser.parse_args().input))))

if __name__=="__main__":
    main()
