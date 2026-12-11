import math
from collections import Counter
from itertools import groupby

def analyze(spec,text):
    if not isinstance(text,str) or len(text)>20000: raise ValueError("Input limit")
    raw=text.split("\n")
    if not 1<=len(raw)<=2000: raise ValueError("Row limit")
    labels=[v.strip() for v in raw if v.strip()]
    counts=Counter(labels)
    ranked=sorted(counts,key=lambda k:(-counts[k],k))
    n=len(labels)
    groups={}
    for v in counts: groups.setdefault(v.casefold(),[]).append(v)
    first={}; last={}
    for i,v in enumerate(raw,1):
        v=v.strip()
        if v: first.setdefault(v,i); last[v]=i
    mode=spec["mode"]
    results={
        "row-count":lambda:len(raw),
        "blank-count":lambda:len(raw)-n,
        "unique-count":lambda:len(counts),
        "frequency-table":lambda:dict(counts),
        "most-common":lambda:[k for k in ranked if counts[k]==counts[ranked[0]]],
        "least-common":lambda:[k for k in ranked if counts[k]==counts[ranked[-1]]],
        "singleton-values":lambda:sorted(k for k in counts if counts[k]==1),
        "duplicate-count":lambda:n-len(counts),
        "duplicate-values":lambda:sorted(k for k in counts if counts[k]>1),
        "entropy":lambda:-sum((v/n)*math.log2(v/n) for v in counts.values()) if n else 0,
        "concentration":lambda:sum((v/n)**2 for v in counts.values()) if n else None,
        "top-three-share":lambda:sum(counts[k] for k in ranked[:3])/n if n else None,
        "case-collisions":lambda:[sorted(v) for k,v in sorted(groups.items()) if len(v)>1],
        "whitespace-issues":lambda:[i for i,v in enumerate(raw,1) if v!=v.strip()],
        "longest-label":lambda:sorted(k for k in counts if len(k)==max(map(len,counts))),
        "shortest-label":lambda:sorted(k for k in counts if len(k)==min(map(len,counts))),
        "transitions":lambda:sum(a.strip()!=b.strip() for a,b in zip(raw,raw[1:])),
        "run-lengths":lambda:[{"label":k,"length":sum(1 for _ in g)} for k,g in groupby(v.strip() for v in raw)],
        "first-occurrence":lambda:first,
        "last-occurrence":lambda:last,
    }
    if mode not in results: raise ValueError("Unknown mode")
    return {"mode":mode,"rows":len(raw),"result":results[mode]()}
