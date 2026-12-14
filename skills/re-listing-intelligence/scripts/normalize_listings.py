from collections import defaultdict
from common import cli, require, ident, number

VALID = {"active","conditional","sold","firm_sold","expired","terminated","withdrawn","suspended","unknown"}
POSITIVE = ("asking_price","original_list_price","final_list_price","sold_price","interior_sqft")
NONNEGATIVE = ("dom","cdom","monthly_maintenance_fee","lot_frontage_ft","lot_depth_ft")

def run(data):
    """Group authorized normalized listings and identify conflicts, without guessing."""
    require(isinstance(data,list), "expected array")
    by_id = defaultdict(list)
    issues = []
    for item in data:
        require(isinstance(item,dict),"listing must be object")
        r = dict(item)
        r["mls_number"] = ident(r["mls_number"],"mls_number").upper()
        r["property_id"] = ident(r["property_id"],"property_id")
        r["status"] = ident(r["status"],"status").lower()
        if r["status"] not in VALID:
            issues.append({"mls_number":r["mls_number"],"issue":"unknown status; map manually","raw":r["status"]})
            r["status_original"] = r["status"]
            r["status"] = "unknown"
        for k in POSITIVE + NONNEGATIVE:
            if r.get(k) is not None:
                number(r[k],k,positive=k in POSITIVE,nonnegative=k in NONNEGATIVE)
        if r not in by_id[r["mls_number"]]:
            by_id[r["mls_number"]].append(r)
    rows = []
    groups = defaultdict(list)
    for mid, records in by_id.items():
        if len(records) != 1:
            issues.append({"mls_number":mid,"issue":"conflicting duplicate listing records withheld","records":records})
        else:
            row = records[0]
            rows.append(row)
            groups[row["property_id"]].append(mid)
    return {"rows":rows,"property_groups":dict(groups),"issues":issues}

if __name__ == "__main__":
    cli(run)
