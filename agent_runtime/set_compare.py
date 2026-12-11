import json
from collections import Counter

def analyze(spec,text):
    if not isinstance(text,str) or len(text)>20000: raise ValueError("Input limit")
    data=json.loads(text)
    if not isinstance(data,dict): raise ValueError("Expected object")
    left=data.get("left"); right=data.get("right")
    if any(not isinstance(v,list) or len(v)>1000 or any(not isinstance(k,str) or not k.strip() for k in v) for v in (left,right)): raise ValueError("Expected arrays of nonblank strings")
    a=set(left); b=set(right); i=a&b; u=a|b
    results={"intersection":lambda:sorted(i),"union":lambda:sorted(u),"left-only":lambda:sorted(a-b),"right-only":lambda:sorted(b-a),"symmetric-difference":lambda:sorted(a^b),"jaccard":lambda:len(i)/len(u) if u else None,"dice":lambda:2*len(i)/(len(a)+len(b)) if a or b else None,"overlap-coefficient":lambda:len(i)/min(len(a),len(b)) if a and b else None,"left-coverage":lambda:len(i)/len(a) if a else None,"right-coverage":lambda:len(i)/len(b) if b else None,"subset":lambda:a<=b,"superset":lambda:a>=b,"equality":lambda:a==b,"disjoint":lambda:not i,"left-duplicates":lambda:{k:n for k,n in Counter(left).items() if n>1},"right-duplicates":lambda:{k:n for k,n in Counter(right).items() if n>1},"left-size":lambda:len(a),"right-size":lambda:len(b),"shared-count":lambda:len(i),"union-count":lambda:len(u)}
    mode=spec["mode"]
    if mode not in results: raise ValueError("Unknown mode")
    return {"mode":mode,"result":results[mode]()}
