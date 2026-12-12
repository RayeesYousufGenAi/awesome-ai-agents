import argparse
import json

def analyze(data):
    budget=data["budget"]
    actual=sum(data["monthly"])
    return {"actual":actual,"remaining":budget-actual}

def main():
    parser=argparse.ArgumentParser(description="Carbon budget variance")
    parser.add_argument("input")
    print(json.dumps(analyze(json.loads(parser.parse_args().input))))

if __name__=="__main__":
    main()
