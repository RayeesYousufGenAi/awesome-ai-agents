import argparse
import json

def analyze(data):
    return {x["id"]:len(set(x["completed"]) & set(data["courses"]))/len(set(data["courses"])) for x in data["staff"]} if data["courses"] else {}

def main():
    parser=argparse.ArgumentParser(description="HR training completion matrix")
    parser.add_argument("input")
    print(json.dumps(analyze(json.loads(parser.parse_args().input))))

if __name__=="__main__":
    main()
