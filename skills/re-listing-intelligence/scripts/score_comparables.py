from common import cli, require, ident, number

WEIGHTS = {
    "freehold":{"location":25,"type_tenure_style":15,"size_layout":15,"lot":15,"condition":15,"recency":10,"parking_features":5},
    "condo":{"building":25,"size_layout":20,"exposure_view_stack":20,"condition":10,"recency":10,"fees_inclusions":5,"floor":5,"parking_locker":5}
}

def run(data):
    """Calculate transparent relevance and evidence coverage from explicit ratings."""
    kind = data["kind"]
    require(kind in WEIGHTS,"invalid kind")
    w = WEIGHTS[kind]
    results = []
    seen = set()
    for r in data["comparables"]:
        i = ident(r["id"],"id")
        require(i not in seen,"duplicate comparable id")
        seen.add(i)
        ratings = r["ratings"]
        require(set(ratings)<=set(w),"unknown factor")
        score = coverage = 0
        for k, weight in w.items():
            v = ratings.get(k)
            if v is None:
                continue
            number(v,k,nonnegative=True)
            require(v<=1,f"{k}: rating must be 0–1")
            score += weight*v
            coverage += weight
        excluded = r.get("excluded_reason")
        tier = ("excluded" if excluded else "insufficient coverage" if coverage<70 else
                "primary" if score>=85 else "strong secondary" if score>=70 else
                "supporting" if score>=55 else "weak")
        results.append({"id":i,"score":round(score,2),"coverage":coverage,"tier":tier,"excluded_reason":excluded})
    return {"kind":kind,"weights":w,"comparables":sorted(results,key=lambda r:(r["tier"]=="excluded",-r["score"]))}

if __name__ == "__main__":
    cli(run)
