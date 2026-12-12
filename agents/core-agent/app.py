import argparse
import json

def analyze(data):
    import math
    rate=data.get("words_per_minute",200)
    if rate<=0: raise ValueError("Invalid rate")
    return math.ceil(len(data["text"].split())/rate)

def main():
    parser=argparse.ArgumentParser(description="Content reading time estimator")
    parser.add_argument("input")
    print(json.dumps(analyze(json.loads(parser.parse_args().input))))

if __name__=="__main__":
    main()
