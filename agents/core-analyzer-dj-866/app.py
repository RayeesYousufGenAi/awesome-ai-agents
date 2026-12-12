import argparse
import json

def analyze(data):
    threshold=data.get("threshold",1)
    return sum(abs(x)>=threshold for x in data["samples"])

def main():
    parser=argparse.ArgumentParser(description="Audio clipping count")
    parser.add_argument("input")
    print(json.dumps(analyze(json.loads(parser.parse_args().input))))

if __name__=="__main__":
    main()
