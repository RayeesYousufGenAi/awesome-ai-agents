import argparse
import json

def analyze(data):
    return [c["id"] for c in data["claims"] if not any(s.startswith("https://") for s in c["sources"])]

def main():
    parser=argparse.ArgumentParser(description="Public source citation coverage")
    parser.add_argument("input")
    print(json.dumps(analyze(json.loads(parser.parse_args().input))))

if __name__=="__main__":
    main()
