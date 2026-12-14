from collections import defaultdict
from common import cli, require, ident, number, date

def run(data):
    """Conservatively group firm sale records and flag ambiguous duplicates."""
    require(isinstance(data,list),"expected array")
    by_fingerprint = defaultdict(list)
    by_id = defaultdict(set)
    by_day = defaultdict(set)
    excluded = []
    issues = []
    for r in data:
        if r.get("status") not in {"sold","firm_sold"}:
            excluded.append({"mls_number":r.get("mls_number"),"reason":"not firm sold"})
            continue
        p = ident(r["property_id"],"property_id")
        d = date(r["sold_date"]).isoformat()
        price = number(r["sold_price"],"sold_price",positive=True)
        ident(r["mls_number"],"mls_number")
        f = (p,d,price)
        if r.get("transaction_id") is not None:
            by_id[ident(r["transaction_id"],"transaction_id")].add(f)
        by_day[(p,d)].add(price)
        by_fingerprint[f].append(r)
    bad = set()
    for tid, fingerprints in by_id.items():
        if len(fingerprints)>1:
            bad.update(fingerprints)
            issues.append({"transaction_id":tid,"issue":"conflicting fingerprint for verified ID"})
    for (p,d), prices in by_day.items():
        if len(prices)>1:
            bad.update((p,d,price) for price in prices)
            issues.append({"property_id":p,"sold_date":d,"issue":"conflicting prices; verify distinct transactions"})
    out = []
    for f, rows in by_fingerprint.items():
        ids = {r["transaction_id"] for r in rows if r.get("transaction_id")}
        if f in bad or len(ids)>1:
            issues.append({"fingerprint":list(f),"issue":"ambiguous transaction withheld"})
            continue
        mls = sorted({r["mls_number"] for r in rows})
        if len(rows)>1 and (not ids or any(not r.get("transaction_id") for r in rows)):
            issues.append({"fingerprint":list(f),"issue":"candidate duplicate; review before using","mls_numbers":mls})
        result = dict(rows[0])
        result.update({"transaction_id":next(iter(ids)) if ids else "candidate:"+"|".join(map(str,f)),
                       "mls_numbers":mls,"requires_review":len(rows)>1 and (not ids or any(not r.get("transaction_id") for r in rows))})
        out.append(result)
    return {"transactions":out,"issues":issues,"excluded":excluded}

if __name__ == "__main__":
    cli(run)
