import argparse
import json

def analyze(data):
    from datetime import date
    return [x["id"] for x in sorted(data["matters"],key=lambda x:(date.fromisoformat(x["deadline"]),x["id"]))]

def main():
    parser=argparse.ArgumentParser(description="Legal matter deadline ordering")
    parser.add_argument("input")
    print(json.dumps(analyze(json.loads(parser.parse_args().input))))

if __name__=="__main__":
    main()
