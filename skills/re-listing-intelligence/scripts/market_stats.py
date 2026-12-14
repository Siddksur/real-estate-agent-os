from common import cli, require, ident, number, date, summary

def run(data):
    """Calculate scoped statistics from reviewed, normalized source records."""
    start,end,as_of = map(date,(data["period_start"],data["period_end"],data["as_of"]))
    require(start<=end<=as_of,"inconsistent period dates")
    months = number(data["months"],"months",positive=True)
    complete = data.get("complete",{})
    sold,active,new = (data[k] for k in ("sold","active","new"))
    seen = set()
    prices, ppsf, original, final, dom = [],[],[],[],[]
    for r in sold:
        tid = ident(r["transaction_id"],"transaction_id")
        require(tid not in seen,"duplicate transaction_id")
        require(not r.get("requires_review"),"unreviewed duplicate transaction")
        seen.add(tid)
        require(start<=date(r["sold_date"])<=end,"sold date outside period")
        price = number(r["sold_price"],"sold_price",positive=True)
        prices.append(price)
        if r.get("interior_sqft_exact") is True and r.get("interior_sqft") is not None:
            ppsf.append(price/number(r["interior_sqft"],"interior_sqft",positive=True))
        for field, target in (("original_list_price",original),("final_list_price",final)):
            if r.get(field) is not None:
                target.append(100*price/number(r[field],field,positive=True))
        if r.get("dom") is not None:
            dom.append(number(r["dom"],"dom",nonnegative=True))
    active_count = len({ident(r["property_id"],"property_id") for r in active})
    new_ids = set()
    for r in new:
        require(start<=date(r["listing_date"])<=end,"new listing date outside period")
        i = ident(r["mls_number"],"mls_number")
        require(i not in new_ids,"duplicate new listing")
        new_ids.add(i)
    n = len(prices)
    return {"period_start":str(start),"period_end":str(end),"as_of":str(as_of),"months":months,
            "complete":{k:complete.get(k) is True for k in ("sold","active","new")},
            "sales_count":n,"active_unique_properties":active_count,"new_unique_mls_listings":len(new_ids),
            "sold_price":summary(prices),"sold_ppsf_exact_only":summary(ppsf),"original_sale_to_list_pct":summary(original),
            "final_sale_to_list_pct":summary(final),"dom":summary(dom),
            "months_of_inventory":active_count/(n/months) if n and complete.get("sold") is True and complete.get("active") is True else None,
            "sales_to_new_listings_pct":100*n/len(new_ids) if new_ids and complete.get("sold") is True and complete.get("new") is True else None,
            "warnings":[f"{k} coverage not confirmed; counts are observed only" for k in ("sold","active","new") if complete.get(k) is not True]}

if __name__ == "__main__":
    cli(run)
