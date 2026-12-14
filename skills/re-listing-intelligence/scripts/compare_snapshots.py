import hashlib
import json
from common import cli, require, ident, timestamp, number

def run(data):
    """Compare like-scoped observed inventory without inferring unobserved sales."""
    p,c = data["previous"],data["current"]
    scope = ident(p["scope_id"],"scope_id")
    require(c["scope_id"]==scope,"scope changed")
    require(timestamp(c["as_of"])>timestamp(p["as_of"]),"current must be later")
    def index(snapshot):
        out = {}
        for r in snapshot["listings"]:
            i = ident(r["mls_number"],"mls_number")
            require(i not in out,"duplicate MLS in snapshot")
            ident(r["property_id"],"property_id")
            ident(r["status"],"status")
            for key in ("asking_price","sold_price"):
                if r.get(key) is not None:
                    number(r[key],key,positive=True)
            out[i] = r
        return out
    prev,cur = index(p),index(c)
    events = []
    def add(i,kind,before,after,**more):
        raw = {"scope":scope,"mls_number":i,"kind":kind,"before":before,"after":after,
               "observed_at":c["as_of"],**more}
        raw["event_id"] = hashlib.sha256(json.dumps(raw,sort_keys=True).encode()).hexdigest()[:24]
        events.append(raw)
    for i,r in sorted(cur.items()):
        if i not in prev:
            add(i,"newly_observed",None,r)
            same = [old for old,v in prev.items() if old!=i and v["property_id"]==r["property_id"]]
            if same: add(i,"possible_relist_or_parallel_listing",sorted(same),i)
        else:
            require(prev[i]["property_id"]==r["property_id"],"MLS identity conflict")
            for key in ("status","asking_price","sold_price"):
                if prev[i].get(key)!=r.get(key):
                    add(i,key+"_changed",prev[i].get(key),r.get(key))
    if p.get("complete") is True and c.get("complete") is True:
        for i in sorted(prev.keys()-cur.keys()):
            add(i,"no_longer_observed_verify_history",prev[i],None)
    return {"scope_id":scope,"as_of":c["as_of"],"complete":c.get("complete") is True,
            "events":events,"note":"Observed changes only. Missing listing is not a sale. Verify status/history; incomplete snapshot is not a new successful baseline."}

if __name__ == "__main__":
    cli(run)
