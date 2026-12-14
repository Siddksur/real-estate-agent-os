from common import cli, require, ident, number

DIMENSIONS = ["kitchen","bathrooms","flooring_interior_finishes","cosmetic_maintenance","functional_layout",
              "natural_light","exterior_curb_appeal","basement","outdoor_space","overall_visual_finish","marketing_presentation"]
ROLES = {"subject","primary_comp","competitor"}
CONFIDENCE = {"low","moderate","high"}
CLASSES = {"superior","similar","inferior","mixed","indeterminate"}
CATEGORIES = {"kitchen","bathrooms","interior_finishes","layout","cosmetic_condition","basement","exterior",
              "natural_light","outdoor_space","overall_finish"}
FORBIDDEN_VALUE_KEYS = {"premium","premium_amount","value_premium","dollar_adjustment","price_adjustment","adjustment","adjustment_amount"}

def listing_report(row):
    mls = ident(row["mls_number"], "mls_number")
    role = row.get("role")
    require(role in ROLES, f"{mls}: role must be one of {sorted(ROLES)}")
    reviewed = row.get("photos_reviewed", 0)
    require(isinstance(reviewed, int) and not isinstance(reviewed, bool) and reviewed >= 0, f"{mls}: photos_reviewed must be a nonnegative integer")
    available = row.get("photos_available")
    if available is not None:
        require(isinstance(available, int) and not isinstance(available, bool) and available >= 0, f"{mls}: photos_available must be a nonnegative integer or null")
        require(reviewed <= available, f"{mls}: photos_reviewed cannot exceed photos_available")
    conf = row.get("confidence")
    require(conf in CONFIDENCE, f"{mls}: confidence must be low, moderate or high")
    ratings = row.get("ratings", {})
    evidence = row.get("rating_evidence", {})
    require(set(ratings) <= set(DIMENSIONS), f"{mls}: unknown rating dimension")
    require(not (FORBIDDEN_VALUE_KEYS & set(row)) and not (FORBIDDEN_VALUE_KEYS & set(ratings)), f"{mls}: valuation premium/adjustment fields are not allowed in visual assessments")
    issues, warnings = [], []
    rated = []
    for k, v in ratings.items():
        if v is None:
            continue
        number(v, k)
        require(isinstance(v, (int, float)) and not isinstance(v, bool) and v == int(v) and 1 <= v <= 5, f"{mls}: {k}: rating must be an integer 1-5 or null")
        rated.append(k)
        if not str(evidence.get(k, "")).strip():
            issues.append(f"{k}: rating has no supporting visual evidence")
    if reviewed == 0 and rated:
        issues.append("ratings present although no photographs were actually reviewed; set ratings to null")
    stag = row.get("staging_or_distortion", {}) or {}
    distorted = any(stag.get(k) for k in ("virtually_staged","digitally_altered","wide_angle_or_enhanced"))
    if stag.get("virtually_staged") or stag.get("digitally_altered"):
        warnings.append("virtual staging or digital alteration: altered areas unknown for finish/condition; presentation rated separately")
    if distorted and conf == "high":
        issues.append("high confidence is not supported when staging or photographic distortion is present")
    if row.get("historical_photos_used"):
        if not row.get("current_condition_corroborated_by"):
            warnings.append("historical photos only: not evidence of current condition; provisional, as at photo date")
            if role == "subject" and rated and conf != "low":
                issues.append("subject condition rated from uncorroborated historical photos must have low confidence")
    if reviewed == 0 and conf != "low":
        issues.append("no photographs reviewed: confidence must be low")
    for c in row.get("description_conflicts", []) or []:
        if c.get("claim") and not c.get("resolved") and not row.get("outstanding_verification_questions"):
            issues.append("unresolved contradiction between MLS description and photos needs an outstanding verification question")
            break
        if c.get("claim") and not c.get("resolved"):
            warnings.append("unresolved description/photo contradiction: " + str(c["claim"]))
    coverage = round(100 * len(rated) / len(DIMENSIONS), 1)
    status = "invalid" if issues else ("provisional" if (reviewed == 0 or warnings or coverage < 70) else "ok")
    return {"mls_number": mls, "role": role, "photos_reviewed": reviewed, "photos_available": available,
            "rated_dimensions": len(rated), "evidence_coverage_pct": coverage, "unknown_dimensions": [d for d in DIMENSIONS if d not in rated],
            "status": status, "issues": issues, "warnings": warnings}

def run(data):
    """Check visual-assessment records and comparison classifications for evidence gaps. Does not value or rate anything."""
    listings = data["listings"]
    require(isinstance(listings, list) and listings, "listings: nonempty array required")
    seen, reports = set(), []
    for row in listings:
        r = listing_report(row)
        require(r["mls_number"] not in seen, "duplicate mls_number")
        seen.add(r["mls_number"])
        reports.append(r)
    by = {r["mls_number"]: r for r in reports}
    subjects = [r for r in reports if r["role"] == "subject"]
    require(len(subjects) <= 1, "at most one subject per assessment")
    subject_reviewed = bool(subjects and subjects[0]["photos_reviewed"] > 0)
    comp_issues = []
    for i, c in enumerate(data.get("comparisons", [])):
        comp = ident(c["comp_mls"], "comp_mls")
        require(c.get("category") in CATEGORIES, f"comparison {i}: unknown category")
        cl = c.get("classification")
        require(cl in CLASSES, f"comparison {i}: unknown classification")
        require(comp in by and by[comp]["role"] != "subject", f"comparison {i}: comp {comp} has no visual record")
        if cl == "indeterminate":
            continue
        tag = f"{comp}/{c['category']}"
        if not str(c.get("evidence", "")).strip():
            comp_issues.append(f"{tag}: classification {cl} has no specific visual evidence")
        if by[comp]["photos_reviewed"] == 0 and not str(c.get("alternative_evidence", "")).strip():
            comp_issues.append(f"{tag}: comp photos not reviewed; classification must be indeterminate or cite alternative evidence")
        if not subject_reviewed and not str(c.get("alternative_evidence", "")).strip() and not c.get("provisional"):
            comp_issues.append(f"{tag}: subject photos not reviewed; classification must be labelled provisional or cite alternative evidence")
    primary_missing = [r["mls_number"] for r in reports if r["role"] in ("subject","primary_comp") and r["photos_reviewed"] == 0]
    label = "provisional" if (primary_missing or not subjects) else "ok"
    invalid = [r["mls_number"] for r in reports if r["status"] == "invalid"]
    return {"visual_evidence_label": "invalid" if (invalid or comp_issues) else label,
            "subject_present": bool(subjects), "subject_photos_reviewed": subject_reviewed,
            "listings_without_reviewed_photos": primary_missing, "listings": reports, "comparison_issues": comp_issues,
            "note": "Provisional means meaningful visual evidence is missing: label the CMA result provisional and explain the impact on value. No valuation premium is derived from ratings."}

if __name__ == "__main__":
    cli(run)
