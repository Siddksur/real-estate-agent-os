# Visual assessment validation cases
Practical cases for checking the visual module. Automated ones run in tests/test_visual_assessment.py with fixtures in tests/fixtures/visual-assessment/; manual cases are for live runs on a new address (do not reuse another client data). Synthetic data only.

| # | Case | Setup | Expected outcome | Automated |
|---|---|---|---|---|
| 1 | Visual evidence present | Subject and primary comp: photos reviewed = available, every rating has visible evidence, classification cites specifics | label ok, coverage 100%, no comparison issues | evidence-present.json |
| 2 | Missing photos | Subject photos_reviewed = 0, comp classified "superior" from listing text | ratings null, confidence low, label invalid until classification is indeterminate or marked provisional with alternative evidence; result then provisional, with value impact explained | missing-photos.json |
| 3 | Virtual staging | Comp virtually staged, confidence "high" | high confidence rejected; at moderate, status provisional; altered areas unknown for finish; marketing presentation rated separately | virtual-staging.json |
| 4 | Condition-rating uncertainty | Only the kitchen is visible; other dimensions unknown | unknown dimensions stay null (never inferior), coverage under 70%, status provisional, low confidence | uncertain-ratings.json |
| 5 | Contradictory MLS description | Remarks say "fully renovated", photos show dated cabinetry | both recorded, rated from the visible, claim unverified; invalid until an outstanding verification question exists, then provisional | contradictory-description.json |
| 6 | Historical photos only | Subject rated from prior-listing photos | provisional, low confidence unless corroborated by recent evidence | test_historical_photos_only |
| 7 | Premium from ratings | Record contains premium or adjustment fields | rejected; no dollar value from visual ratings | test_no_valuation_premium_fields |
| 8 | Photo count overstated | photos_reviewed above photos_available | rejected | test_photos_reviewed_cannot_exceed_available |

Manual checks on a live run: (a) screenshots/image analysis actually show each gallery image rendered (not alt text); (b) the CMA states photos reviewed vs available for the subject and every primary comp; (c) the Visual Comparable Assessment table has specific evidence for each classification; (d) no secondary-suite status inferred; (e) a purchase-price evaluation shows independent and reconciled valuations; (f) photo retention matches licensing.
