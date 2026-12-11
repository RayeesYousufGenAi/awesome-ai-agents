from decimal import Decimal, DecimalException, localcontext

def calculate(mode,text):
    if len(text)>200:
        raise ValueError("Input too long")
    try:
        v=[Decimal(x.strip()) for x in text.split(",")]
        if any(not x.is_finite() or x<0 or x>Decimal("1e12") or (x and x<Decimal("0.000001")) for x in v):
            raise ValueError("Use zero or positive values from 0.000001 to 1e12")
        with localcontext() as ctx:
            ctx.prec=40
            return _calculate(mode,v)
    except DecimalException as exc:
        raise ValueError("Invalid numbers or zero denominator") from exc

def _calculate(mode,v):
    if mode == "average-order-value":
        if len(v) != 2:
            raise ValueError("Incorrect input count")
        a,b=v
        return {"value": format((a/b).quantize(Decimal("0.01")), "f")}
    if mode == "customer-acquisition-cost":
        if len(v) != 2:
            raise ValueError("Incorrect input count")
        a,b=v
        return {"value": format((a/b).quantize(Decimal("0.01")), "f")}
    if mode == "return-on-ad-spend":
        if len(v) != 2:
            raise ValueError("Incorrect input count")
        a,b=v
        return {"value": format((a/b).quantize(Decimal("0.01")), "f")}
    if mode == "inventory-days-on-hand":
        if len(v) != 2:
            raise ValueError("Incorrect input count")
        a,b=v
        return {"value": format((a/b).quantize(Decimal("0.01")), "f")}
    if mode == "cost-per-ticket":
        if len(v) != 2:
            raise ValueError("Incorrect input count")
        a,b=v
        return {"value": format((a/b).quantize(Decimal("0.01")), "f")}
    if mode == "revenue-per-employee":
        if len(v) != 2:
            raise ValueError("Incorrect input count")
        a,b=v
        return {"value": format((a/b).quantize(Decimal("0.01")), "f")}
    if mode == "average-handle-time":
        if len(v) != 2:
            raise ValueError("Incorrect input count")
        a,b=v
        return {"value": format((a/b).quantize(Decimal("0.01")), "f")}
    if mode == "cost-per-hire":
        if len(v) != 2:
            raise ValueError("Incorrect input count")
        a,b=v
        return {"value": format((a/b).quantize(Decimal("0.01")), "f")}
    if mode == "inventory-turnover-ratio":
        if len(v) != 2:
            raise ValueError("Incorrect input count")
        a,b=v
        return {"value": format((a/b).quantize(Decimal("0.01")), "f")}
    if mode == "working-capital-calculator":
        if len(v) != 2:
            raise ValueError("Incorrect input count")
        a,b=v
        return {"value": format((a-b).quantize(Decimal("0.01")), "f")}
    if mode == "current-ratio-calculator":
        if len(v) != 2:
            raise ValueError("Incorrect input count")
        a,b=v
        return {"value": format((a/b).quantize(Decimal("0.01")), "f")}
    if mode == "quick-ratio-calculator":
        if len(v) != 3:
            raise ValueError("Incorrect input count")
        a,b,c=v
        return {"value": format(((a+b)/c).quantize(Decimal("0.01")), "f")}
    if mode == "net-profit-margin-calculator":
        if len(v) != 2:
            raise ValueError("Incorrect input count")
        a,b=v
        return {"value": format((100*(a-b)/a).quantize(Decimal("0.01")), "f")}
    if mode == "revenue-growth-calculator":
        if len(v) != 2:
            raise ValueError("Incorrect input count")
        a,b=v
        return {"value": format((100*(b-a)/a).quantize(Decimal("0.01")), "f")}
    if mode == "budget-utilization-calculator":
        if len(v) != 2:
            raise ValueError("Incorrect input count")
        a,b=v
        return {"value": format((100*a/b).quantize(Decimal("0.01")), "f")}
    if mode == "on-time-delivery-rate":
        if len(v) != 2:
            raise ValueError("Incorrect input count")
        a,b=v
        if a>b:
            raise ValueError("Numerator cannot exceed total")
        return {"value": format((100*a/b).quantize(Decimal("0.01")), "f")}
    if mode == "order-fill-rate":
        if len(v) != 2:
            raise ValueError("Incorrect input count")
        a,b=v
        if a>b:
            raise ValueError("Numerator cannot exceed total")
        return {"value": format((100*a/b).quantize(Decimal("0.01")), "f")}
    if mode == "manufacturing-yield-rate":
        if len(v) != 2:
            raise ValueError("Incorrect input count")
        a,b=v
        if a>b:
            raise ValueError("Numerator cannot exceed total")
        return {"value": format((100*a/b).quantize(Decimal("0.01")), "f")}
    if mode == "scrap-rate-calculator":
        if len(v) != 2:
            raise ValueError("Incorrect input count")
        a,b=v
        if a>b:
            raise ValueError("Numerator cannot exceed total")
        return {"value": format((100*a/b).quantize(Decimal("0.01")), "f")}
    if mode == "service-availability-calculator":
        if len(v) != 2:
            raise ValueError("Incorrect input count")
        a,b=v
        if a>b:
            raise ValueError("Numerator cannot exceed total")
        return {"value": format((100*a/b).quantize(Decimal("0.01")), "f")}
    if mode == "mean-time-to-repair":
        if len(v) != 2:
            raise ValueError("Incorrect input count")
        a,b=v
        return {"value": format((a/b).quantize(Decimal("0.01")), "f")}
    if mode == "mean-time-between-failures":
        if len(v) != 2:
            raise ValueError("Incorrect input count")
        a,b=v
        return {"value": format((a/b).quantize(Decimal("0.01")), "f")}
    if mode == "email-click-rate":
        if len(v) != 2:
            raise ValueError("Incorrect input count")
        a,b=v
        if a>b:
            raise ValueError("Numerator cannot exceed total")
        return {"value": format((100*a/b).quantize(Decimal("0.01")), "f")}
    if mode == "subscription-churn-rate":
        if len(v) != 2:
            raise ValueError("Incorrect input count")
        a,b=v
        if a>b:
            raise ValueError("Numerator cannot exceed total")
        return {"value": format((100*a/b).quantize(Decimal("0.01")), "f")}
    raise ValueError("Unsupported metric")
