# Valuation and pricing
Use direct sold comparables and matched evidence; reflect effective date. Firm MLS sale differs from verified legal transfer. Condition rubric: 1 original/substantial updates, 2 dated functional, 3 maintained/partial updates, 4 substantially renovated, 5 comprehensive high-quality/custom; unknown if not verified. Photo observations cannot confirm structure, roof/plumbing/mechanicals. Cost of renovation not equal to value contribution.

Adjust comp toward subject: superior comp feature → negative adjustment; inferior → positive, only if supported. For each time/location/size/lot/tenure/layout/condition/parking/basement/fees/floor/view adjustment record factor, sign, amount or range, source, matched comparable support, uncertainty and correlated features. Do not double count condition and individual upgrades, floor and view, area and beds. If amount unsupported, leave null, explain qualitatively, widen or withhold range. No fixed school/view/parking premium. Market time changes require matched segment or appropriate index evidence, not average mix changes.

## Reconciliation
Use high relevance actual sales, not a raw PPSF × size or broad averages. Assess adjusted indications if supported, compare unadjusted facts and test removing weakest or outlier, timing and adjustment assumptions. The script summarizes explicit evidence only: weighted mean/median and leave-one-out range are diagnostics, not valuation. Use agent/LLM reasoned reconciliation to present defensible lower/central/upper values, assumptions and source; avoid false precision. If no credible estimate, say so. High confidence requires multiple similar recent sales, verified subject and limited adjustments, consistency; moderate with uncertainty/expanded search; low for rare property, inaccessible data or unsupported adjustments. No numerical probabilities absent calibration.

## Listing strategy
Separate market value from asking price, seller expectations and target timeline. Competitive (potential activity, risk no competition), market-aligned (direct evidence, negotiation), aspirational (above strongest evidence, longer exposure/search filter risk). Provide proposed asking price only with evidence and agent approval. Consider seller objectives, current competition, absorption, presentation, exposure; no guarantees of offers/sale timing. Suggest evidence-based review triggers (e.g. material direct sale, sustained inadequate showing response, credible feedback). Update recommendation as evidence changes, not automatic price changes.

## Outcome review
Freeze original estimate, date and data snapshot. At firm sale/closing where verified, capture actual price, dates, asking history, exposure, improvements, market changes and agent notes. Compute signed error (estimate minus sale), absolute percentage error and interval coverage only with valid inputs. Actual sale later is not necessarily original-date value. Group by market/type/coverage/confidence; assess sample size, mean absolute error, median absolute % error, bias and coverage. Never leak future data into retrospective CMA. Propose method changes for agent review, not silent self-training.

## Anchoring bias: purchase-price check when the subject recently sold
Applies when the subject sold recently and the question is whether the price paid was market value.
1. Build an independent comp-based valuation WITHOUT using the subject's own sale price as an anchor, input, tiebreaker or sanity check (exclude it from comps, time indices fitted to it and any weighting).
2. Document that independent range, its central indication if justified, and its uncertainty BEFORE reconciling.
3. Then consider the subject's own sale as additional direct evidence, together with its exposure (DOM, listing history, price changes, prior unsuccessful attempts) and transaction circumstances (conditions, multiple offers, vendor motivation if documented, sale type, relation of parties, any co-op/agent involvement). Never invent circumstances.
4. Produce the final reconciled valuation (range, central indication if justified, confidence).
5. Explain meaningful differences between the independent and reconciled estimates and what drove them.
Never count the subject's own sale as an independent comparable supporting itself; it is evidence about the subject, shown separately from the comp set. The report shows both estimates side by side.

## Time adjustments
Prefer verified monthly historical index data for the matched segment (official reports, with source and period) or better-matched transaction evidence (repeat sales/paired sales). A prorated annual change (e.g. a year-over-year benchmark spread across months) is an approximate scenario, not a definitive adjustment: present it as a sensitivity, keep the adjustment amount null in reconcile_valuation input unless supported, and widen the range accordingly. Verify index figures against the primary publisher (market-statistics.md).

## Expired, terminated and withdrawn listings
These show market exposure and possible pricing resistance at that price and time; they are not conclusive proof that a price could not be achieved (marketing quality, timing, conditions, listing strategy and seller choices also matter). Report them as exposure evidence, not as a ceiling.

## Visual evidence in valuation
Visual findings (references/visual-property-assessment.md) support comparability and confidence only. Derive no numeric premium directly from visual ratings. Count each visual characteristic once: in the condition/layout comparable score or in a supported matched-pair adjustment, never both, and not again as separate upgrade line items. Unknown visual evidence reduces confidence/coverage and may widen or provisionally label the range; it is never read as inferior condition. If meaningful visual evidence is missing, label the result provisional and explain the potential impact on value.
