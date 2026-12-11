import argparse
import json

def analyze(data):
    return [{"item":r["item"],"variance":r["actual"]-r["budget"]} for r in data["items"]]

def main():
    parser=argparse.ArgumentParser(description="Interior project cost variance")
    parser.add_argument("input")
    print(json.dumps(analyze(json.loads(parser.parse_args().input))))

if __name__=="__main__":
    main()
