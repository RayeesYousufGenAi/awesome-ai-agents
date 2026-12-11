import argparse
import json

def analyze(data):
    return {x["id"]:max(0,x["target"]-x["stock"]-x.get("incoming",0)) for x in data["supplies"]}

def main():
    parser=argparse.ArgumentParser(description="Clinic supply reorder report")
    parser.add_argument("input")
    print(json.dumps(analyze(json.loads(parser.parse_args().input))))

if __name__=="__main__":
    main()
