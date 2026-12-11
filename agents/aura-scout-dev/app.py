import argparse
import json

def analyze(data):
    return sorted(k for k in data["expected"] if data["actual"].get(k)!=data["expected"][k])

def main():
    parser=argparse.ArgumentParser(description="Build artifact checksum comparison")
    parser.add_argument("input")
    print(json.dumps(analyze(json.loads(parser.parse_args().input))))

if __name__=="__main__":
    main()
