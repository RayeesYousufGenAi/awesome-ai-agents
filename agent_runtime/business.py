from decimal import Decimal, InvalidOperation, ROUND_CEILING

def calculate(mode,text):
    try:
        v=[Decimal(x.strip()) for x in text.split(",")]
    except InvalidOperation as exc:
        raise ValueError("Invalid numbers") from exc
    if any(not x.is_finite() or x<0 or x>Decimal("1e12") for x in v):
        raise ValueError("Use finite nonnegative values up to 1e12")
    expected={"break_even":3,"margin":2,"reorder":3,"capacity":2,"returns":2,"funnel":3}
    if len(v)!=expected.get(mode):
        raise ValueError("Incorrect number of values")
    def pct(a,b):
        if b<=0:
            raise ValueError("Denominator must be positive")
        return str((100*a/b).quantize(Decimal("0.01")))
    a,b=v[:2]
    if mode=="break_even":
        if b<=v[2]:
            raise ValueError("Price must exceed unit cost")
        return {"break_even_units":str((a/(b-v[2])).to_integral_value(rounding=ROUND_CEILING))}
    if mode=="margin":
        return {"gross_profit":str(a-b),"gross_margin_percent":pct(a-b,a)}
    if mode=="reorder":
        return {"reorder_point":str((a*b+v[2]).to_integral_value(rounding=ROUND_CEILING))}
    if mode=="capacity":
        return {"utilization_percent":pct(a,b)}
    if mode=="returns":
        if a>b:
            raise ValueError("Returns cannot exceed sales")
        return {"return_rate_percent":pct(a,b)}
    if mode=="funnel":
        if not a>=b>=v[2]:
            raise ValueError("Funnel counts must be nonincreasing")
        return {"lead_rate_percent":pct(b,a),"order_rate_percent":pct(v[2],a),"lead_to_order_percent":pct(v[2],b) if b else None}
