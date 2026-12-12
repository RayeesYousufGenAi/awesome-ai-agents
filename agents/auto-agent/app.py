import argparse
import json

def analyze(data):
    required=set(data["required"])
    return {x["id"]:sorted(required-set(x["completed"])) for x in data["employees"]}

def main():
    parser=argparse.ArgumentParser(description="HR onboarding prerequisite audit")
    parser.add_argument("input")
    print(json.dumps(analyze(json.loads(parser.parse_args().input))))

if __name__=="__main__":
    main()
