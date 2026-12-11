"""Support queue shortest-job scheduling."""
import argparse
import json

def analyze(data):
    jobs=data["jobs"]
    if any(j["minutes"]<=0 for j in jobs):
        raise ValueError("Duration must be positive")
    elapsed=0
    result=[]
    for j in sorted(jobs,key=lambda j:(j["minutes"],j["id"])):
        result.append({"id":j["id"],"wait":elapsed})
        elapsed+=j["minutes"]
    return result

def main():
    parser=argparse.ArgumentParser(description="Support queue shortest-job scheduling")
    parser.add_argument("input",help="JSON input")
    args=parser.parse_args()
    print(json.dumps(analyze(json.loads(args.input))))

if __name__=="__main__":
    main()
