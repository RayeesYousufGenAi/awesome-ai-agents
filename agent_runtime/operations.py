from decimal import Decimal, InvalidOperation

def calculate(mode,text):
    if len(text)>200:
        raise ValueError("Input too long")
    try:
        v=[Decimal(x.strip()) for x in text.split(",")]
    except InvalidOperation as exc:
        raise ValueError("Invalid numeric input") from exc
    if any(not x.is_finite() or x<0 or x>Decimal("1e9") for x in v):
        raise ValueError("Use finite nonnegative values up to 1e9")
    if len(v)!={"funnel":3,"variance":2,"sprint":4,"ratio":2}.get(mode):
        raise ValueError("Incorrect input count")
    def pct(a,b):
        if b<=0:
            raise ValueError("Denominator must be positive")
        return str((100*a/b).quantize(Decimal("0.01")))
    a,b=v[:2]
    if mode=="funnel":
        if not a>=b>=v[2]:
            raise ValueError("Counts must be nonincreasing")
        return {"interview_rate":pct(b,a),"hire_rate":pct(v[2],a),"interview_to_hire":pct(v[2],b) if b else None}
    if mode=="variance":
        return {"variance_days":str(b-a),"variance_percent":pct(b-a,a)}
    if mode=="sprint":
        if v[3]>100 or v[2]>24:
            raise ValueError("Focus cannot exceed 100% or hours exceed 24/day")
        return {"available_hours":str(a*b*v[2]*v[3]/100)}
    if mode=="ratio":
        if a>b:
            raise ValueError("Numerator cannot exceed total")
        return {"rate_percent":pct(a,b),"remaining":str(b-a)}
