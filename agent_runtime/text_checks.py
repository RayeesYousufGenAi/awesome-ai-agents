import re
from collections import Counter
from datetime import date

def analyze(spec,text):
    if not isinstance(text,str) or len(text)>20000:
        raise ValueError("Provide at most 20,000 characters")
    lines=text.splitlines()
    mode=spec["mode"]
    words=re.findall(r"\b[\w]+\b",text.casefold())
    if mode=="word-count":
        return {"words":len(words),"characters":len(text),"nonempty_lines":sum(bool(x.strip()) for x in lines)}
    if mode=="keyword-coverage":
        return {"counts":{k:len(re.findall(r"(?<!\w)"+re.escape(k.casefold())+r"(?!\w)",text.casefold())) for k in spec["keywords"]}}
    if mode=="duplicate-lines":
        groups={}
        for i,line in enumerate(lines,1):
            normalized=" ".join(line.casefold().split())
            if normalized: groups.setdefault(normalized,[]).append(i)
        return {"duplicate_groups":[v for v in groups.values() if len(v)>1]}
    if mode=="long-lines":
        return {"lines":[{"line":i,"length":len(line)} for i,line in enumerate(lines,1) if len(line)>120]}
    if mode=="heading-inventory":
        return {"headings":[{"line":i,"level":len(m.group(1)),"title":m.group(2)} for i,line in enumerate(lines,1) if (m:=re.match(r"^(#{1,6})\s+(.+)$",line))]}
    if mode=="placeholder-screen":
        return {"matches":[{"line":i,"marker":m.group()} for i,line in enumerate(lines,1) for m in re.finditer(r"\b(?:TODO|TBD|FIXME|PLACEHOLDER)\b",line,re.I)]}
    if mode=="date-inventory":
        valid=[]; invalid=[]
        for m in re.finditer(r"(?<!\d)\d{4}-\d{2}-\d{2}(?!\d)",text):
            try:
                date.fromisoformat(m.group())
                valid.append(m.group())
            except ValueError:
                invalid.append(m.group())
        return {"valid":valid,"invalid":invalid}
    if mode=="number-inventory":
        return {"tokens":re.findall(r"(?<!\w)[+-]?\d+(?:\.\d+)?(?!\w)",text)}
    if mode=="term-frequency":
        return {"terms":dict(Counter(w for w in words if len(w)>=3).most_common(30))}
    if mode=="line-length-summary":
        lengths=[len(line) for line in lines if line.strip()]
        return {"count":len(lengths),"min":min(lengths) if lengths else None,"max":max(lengths) if lengths else None,"mean":sum(lengths)/len(lengths) if lengths else None}
    raise ValueError("Unknown text check")
