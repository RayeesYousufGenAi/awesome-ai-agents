import argparse
import json

def analyze(data):
    from collections import Counter
    from datetime import datetime
    return dict(Counter(str(datetime.fromisoformat(t).hour) for t in data["timestamps"]))

def main():
    parser=argparse.ArgumentParser(description="Ticket arrival histogram")
    parser.add_argument("input")
    print(json.dumps(analyze(json.loads(parser.parse_args().input))))

if __name__=="__main__":
    main()
