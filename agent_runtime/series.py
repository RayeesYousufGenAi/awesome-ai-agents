import math
import statistics

def analyze(spec, text):
    if not isinstance(text, str) or len(text)>20000:
        raise ValueError("Input limit")
    parts=text.replace("\n",",").split(",")
    if not 1<=len(parts)<=2000:
        raise ValueError("Observation limit")
    x=[float(p.strip()) for p in parts]
    if any(not math.isfinite(v) or abs(v)>1e12 for v in x):
        raise ValueError("Invalid numeric observation")
    mode=spec["mode"]
    if mode=="median": result=statistics.median(x)
    elif mode=="quartiles": result=statistics.quantiles(x,n=4,method="inclusive") if len(x)>1 else [x[0]]*3
    elif mode=="range": result=max(x)-min(x)
    elif mode=="mean-absolute-deviation":
        mean=statistics.mean(x)
        result=statistics.mean(abs(v-mean) for v in x)
    elif mode=="population-variance": result=statistics.pvariance(x)
    elif mode=="zero-count": result=sum(v==0 for v in x)
    elif mode=="negative-count": result=sum(v<0 for v in x)
    elif mode=="positive-count": result=sum(v>0 for v in x)
    elif mode=="distinct-count": result=len(set(x))
    elif mode=="consecutive-deltas": result=[b-a for a,b in zip(x,x[1:])]
    else: raise ValueError("Unknown mode")
    return {"observations":len(x),"mode":mode,"result":result}
