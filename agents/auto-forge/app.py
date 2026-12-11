import argparse
import json

def analyze(data):
    latest={}
    for x in data["documents"]:
        latest[x["id"]]=max(latest.get(x["id"],0),x["version"])
    return latest

def main():
    parser=argparse.ArgumentParser(description="Contract document version audit")
    parser.add_argument("input")
    print(json.dumps(analyze(json.loads(parser.parse_args().input))))

if __name__=="__main__":
    main()
