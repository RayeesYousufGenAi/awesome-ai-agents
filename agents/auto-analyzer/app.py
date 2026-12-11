import argparse
import json

def analyze(data):
    from collections import defaultdict
    groups=defaultdict(lambda:[0,0])
    for x in data["units"]:
        g=groups[x["building"]]; g[0]+=1; g[1]+=int(not x["occupied"])
    return {k:v[1]/v[0] for k,v in groups.items()}

def main():
    parser=argparse.ArgumentParser(description="Property vacancy rate")
    parser.add_argument("input")
    print(json.dumps(analyze(json.loads(parser.parse_args().input))))

if __name__=="__main__":
    main()
