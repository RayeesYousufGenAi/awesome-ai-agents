"""Fashion size stock allocation."""
import argparse
import json

def analyze(data):
    stock=data["stock"]; weights=data["weights"]
    if stock<0 or not weights or min(weights.values())<0 or sum(weights.values())<=0: raise ValueError("Invalid allocation")
    raw={k:stock*v/sum(weights.values()) for k,v in weights.items()}
    out={k:int(v) for k,v in raw.items()}
    for k in sorted(raw,key=lambda k:(-(raw[k]-out[k]),k))[:stock-sum(out.values())]: out[k]+=1
    return out

def main():
    parser=argparse.ArgumentParser(description="Fashion size stock allocation")
    parser.add_argument("input",help="JSON input")
    args=parser.parse_args()
    print(json.dumps(analyze(json.loads(args.input))))

if __name__=="__main__":
    main()
