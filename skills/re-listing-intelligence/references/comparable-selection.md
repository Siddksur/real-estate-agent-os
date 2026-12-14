# Selecting comparable properties
**Adapt to your board:** tenure and property-class names differ by region; map them to the local equivalents (freehold-type versus condominium or strata or co-op, and association-governed homes). The weights below are a heuristic starting model.
Start same market, similar tenure/type/style, recent 90-day sold window. Use subject size roughly ±15–20% if exact; comparable bedrooms above grade, functional baths, lot/condition/parking. No price target filter. If thin, broaden date to 180 then 365, or geography to demonstrably similar adjacent micro-market; relax one dimension at a time, log why. Older exact stack may be superior to recent weak location. Determine search strategy by evidence and current market. Use all credible sold evidence; prioritize perhaps 3–6 primary if available, no artificial quota. Active, conditional, expired statuses contextual only.

Freehold hierarchy: same street/lot and style > adjacent physically equivalent streets > same neighbourhood/similar stock > demonstrated similar nearby neighbourhood > macro context. Condo: same building and stack/exposure > same building similar layout > proven substitute building > wider micro-market > broad context. Never classify by radius alone. Identify fundamental mismatch (wrong tenure/class, unverifiable transaction, material incompatibility) and exclude/downgrade despite a numeric score. Do not exclude inconvenient prices; investigate outliers.

## Scoring starting model
Use scripts/score_comparables.py with 0–1 observed similarity ratings, null for unknown. Each score = sum(weight × rating) / total possible points × 100; coverage = known-weight / total. Unknowns get no points, not assumed inferior; explicitly distinguish low score from low coverage. A mismatch/exclusion overrides tiers. For low coverage withhold confident classification; do not use score as accuracy probability or dollar adjustments.

| Factor | Freehold weight |
|---|---:|
| location | 25 |
| type_tenure_style | 15 |
| size_layout | 15 |
| lot | 15 |
| condition | 15 |
| recency | 10 |
| parking_features | 5 |

| Factor | Condo weight |
|---|---:|
| building | 25 |
| size_layout | 20 |
| exposure_view_stack | 20 |
| condition | 10 |
| recency | 10 |
| fees_inclusions | 5 |
| floor | 5 |
| parking_locker | 5 |

Rating anchors: 1 near-identical documented; .75 close; .5 meaningful differences; .25 weak; 0 documented mismatch. Record rationale and source per factor; recency relative to effective date and market movement. Scores 85–100 primary; 70–84 strong secondary; 55–69 supporting; <55 generally weak. Coverage under 70% -> insufficient coverage, regardless of points. Agent can revise weights only with documented rationale and validation. Use qualitative ranking and judgement too.

Record comparable address, MLS, status, date, price, original/final ask, DOM, size/source, lot or exposure, type, condition/evidence, parking, score/coverage, inclusion/exclusion reason and source. Separate property/listing/transaction identity. Explain why excluded otherwise plausible candidates, no cherry-picking. Price adjustments are separate independent evidence, not derived mechanically from points.

## Visual evidence in scoring (see visual-property-assessment.md)
The relevance weights and bands above are unchanged. Condition and size_layout ratings must now cite the relevant visual findings (MLS number, photos reviewed, rooms seen) wherever photos were inspected, and say plainly when they rest on remarks or year built only.
- Keep these distinct in the rationale: visual finish similarity (how alike the finishes look); actual condition (only where verified by documents, inspection, recent photos or agent knowledge); renovation quality (apparent workmanship and scope, with verified specs separated from visual impressions); layout functionality (plan, flow, usable rooms); property presentation (staging, photography, marketing), which is never scored as condition.
- Map each characteristic to one factor only. condition carries finish similarity, apparent cosmetic maintenance and renovation quality as a single 0–1 judgement; size_layout carries layout functionality and size; lot and parking_features keep their own. Do not give the kitchen, bathrooms or flooring a separate credit as well as in condition, and do not count a feature again in a valuation adjustment (valuation.md).
- Unknown visual evidence is null (it lowers coverage); it is not 0 or 0.25 and not "inferior". With low coverage keep the existing insufficient-coverage rule.
- A comp that is visually superior in one category still needs its lot, size, layout, location and parking differences weighed before it is tiered as primary. Do not classify a comp as superior/inferior in finish if the subject's photos were not reviewed (provisional only, per the visual module).
- Record in the comparable record: visual_assessment_ref (the visual-assessment record for that MLS number) and the photo coverage; place the comp's Visual Comparable Assessment row in the CMA.
- Further instructions may extend this section; add new subsections rather than replacing the scoring model.
