import argparse
import json

def analyze(data):
    limit=data["limit"]
    return [{"id":x["id"],"length":len(x["headline"])} for x in data["articles"] if len(x["headline"])>limit]

def main():
    parser=argparse.ArgumentParser(description="Content headline length audit")
    parser.add_argument("input")
    print(json.dumps(analyze(json.loads(parser.parse_args().input))))

if __name__=="__main__":
    main()
