from common import cli, require, ident, number, summary

def weighted_mean(rows):
    return sum(v*w for v,w in rows)/sum(w for v,w in rows) if rows else None

def weighted_median(rows):
    if not rows: return None
    rows = sorted(rows)
    half = sum(w for _,w in rows)/2
    accum = 0
    for v,w in rows:
        accum += w
        if accum >= half:
            return v

def run(data):
    """Diagnostic reconciliation only; no automated recommended market value."""
    results,excluded = [],[]
    seen = set()
    for r in data["comparables"]:
        i = ident(r["id"],"id")
        require(i not in seen,"duplicate comparable")
        seen.add(i)
        if r.get("eligible") is not True:
            excluded.append({"id":i,"reason":"not explicitly eligible"})
            continue
        price = number(r["sold_price"],"sold_price",positive=True)
        w = number(r["weight"],"weight",positive=True)
        a = r["adjustments"]
        require(isinstance(a,list),"adjustments must be explicit array")
        if any(v.get("amount") is None for v in a):
            excluded.append({"id":i,"reason":"unresolved adjustment"})
            continue
        total = 0
        for v in a:
            ident(v["evidence"],"adjustment evidence")
            total += number(v["amount"],"adjustment amount")
        require(price+total>0,"nonpositive adjusted value")
        results.append({"id":i,"sold_price":price,"adjustment_total":total,"adjusted_value":price+total,"weight":w})
    pairs = [(r["adjusted_value"],r["weight"]) for r in results]
    loo = [weighted_mean(pairs[:i]+pairs[i+1:]) for i in range(len(pairs))] if len(pairs)>1 else []
    return {"adjusted_comparables":results,"excluded":excluded,"weighted_mean":weighted_mean(pairs),
            "weighted_median":weighted_median(pairs),"observed_adjusted_indications":summary([v for v,w in pairs]),
            "leave_one_out_weighted_mean":summary(loo),"note":"Diagnostics only; agent must reconcile value range and uncertainty."}

if __name__ == "__main__":
    cli(run)
