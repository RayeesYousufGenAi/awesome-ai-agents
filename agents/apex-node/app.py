"""Linear demand forecast."""
import argparse
import json

def analyze(data):
    y=data["sales"]
    if len(y)<2 or any(v<0 for v in y):
        raise ValueError("Need at least two nonnegative observations")
    n=len(y)
    mx=(n-1)/2
    my=sum(y)/n
    slope=sum((i-mx)*(v-my) for i,v in enumerate(y))/sum((i-mx)**2 for i in range(n))
    return round(max(0,my+slope*(n-mx)),6)

def main():
    parser=argparse.ArgumentParser(description="Linear demand forecast")
    parser.add_argument("input",help="JSON input")
    args=parser.parse_args()
    print(json.dumps(analyze(json.loads(args.input))))

if __name__=="__main__":
    main()
