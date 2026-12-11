import argparse
import json

def analyze(data):
    old=data["expected"]; new=data["actual"]
    return {"missing":sorted(old.keys()-new.keys()),"added":sorted(new.keys()-old.keys()),"changed":sorted(k for k in old.keys()&new.keys() if old[k]!=new[k])}

def main():
    parser=argparse.ArgumentParser(description="Build artifact checksum manifest comparison")
    parser.add_argument("input")
    print(json.dumps(analyze(json.loads(parser.parse_args().input))))

if __name__=="__main__":
    main()
