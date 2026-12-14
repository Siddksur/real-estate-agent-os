# Persistent knowledge and learning
Start with authorized local JSON or Markdown files under re-team/knowledge/ and stable IDs; a database the client already has is an optional integration. Prefer exact structured fields for entity match; semantic retrieval for observations with geographic filters. Do not assume persistent memory exists or move MLS content to unapproved storage. Store only authorized data, derived knowledge or references; no credentials or unnecessary PII. The filesystem and any database are optional integrations; create no new infrastructure without the owner's approval. Restrict access by brokerage/team; agree on retention, deletion and access controls before production.

## Data model
- properties (property_id, canonical address/unit, verified parcel when allowed, tenure/type, sources)
- listings (MLS ID, property_id, status, dates, ask, source)
- transactions (verified transaction ID, property_id, MLS IDs, dates, sold price, source)
- listing_events (listing/property IDs, dated event, before/after)
- neighbourhood_profiles, street_profiles, condo_building_profiles (stable entity ID, scope, characteristics, source record IDs, review date)
- hyperlocal_observations (assets/knowledge-record.json)
- agent_feedback (scope, actual observation, author role, evidence, review status)
- valuation_runs, valuation_comparables, valuation_outcomes (run ID, effective date, frozen inputs, scores/adjustments, estimate range, outcome, timing)
- monitoring_snapshots, monitoring_events (scope ID, timestamps, unique events)
- source_records (source ID, provider/URL or MLS reference, retrieval/date observed, coverage, permissions)
Use relational identifiers and indexes on normalized address/unit/building/street/municipality and dates; vector indexing optional, never identity substitute. Use versioned immutable records for valuations, corrections via supersedes, not destructive overwrite. Require tenant isolation and least privilege for DB; use approved credentials managed externally, not in skill.

## File alternative
knowledge/{neighbourhoods,streets,condo-buildings,observations,agent-feedback,valuations,outcomes,monitoring,sources}/. Stable ID + timestamp. Use assets templates, check successful readback; if not available output proposed record and label unsaved.
## Retrieve
Exact property > building/street > community > similar type. Filter by entity, applicability, evidence status and as-of; include conflicting records. Reverify active, fee, proposed development and status-certificate claims on current relevant task. Revalidate observed premiums with current sales; review old geographic/physical facts periodically. Never treat stored agent belief as verified market law.
## Record
Capture scope, precise claim, source(s), evidence type, sample/date range, confidence, limitations, created/verified/review timestamps, author role, approval, status, supersedes, retention class. Types: official record, verified transaction, agent firsthand, matched sales, repeated feedback, public report, unverified claim, inference. States: unverified, provisional, corroborated, agent-approved, disputed, outdated, superseded. Agent approval ≠ independent proof. An inference remains provisional. For agent notes, preserve wording and applicability, ask only when ambiguous.
## Learning cycle
At every CMA, retrieve and test; propose new records; reconcile duplicates/contradictions; verify save if permitted. On correction, revise current report and persist scoped reason/evidence; do not silently alter universal weights. On actual sale, link frozen original run and outcome, compute diagnostics per valuation.md, investigate timing/condition/market changes; no future input in backtests. Report sample, bias and error by type/market; propose changes for agent approval. Use previous CMAs from authorized files, examples of excluded comps and first-hand observations as seed data. Do not claim improved accuracy until it is measured.

## Visual research knowledge
Store structured hyperlocal records (assets/knowledge-record.json, category "visual_finish_pattern", "view_stack_pattern", "reno_quality_segment" or "layout_limitation") only for credible, evidence-supported observations from visual research, for example: recurring finish differences between custom builders on a street; condo stacks with materially different views or exposure; typical kitchen and bathroom renovation quality in a price segment; common layout limitations in a specific housing stock. Each record needs scope (street/building/segment/builder, property type, date range), the MLS numbers or source references behind it (references, not photos, unless licensing allows), sample_size, photos actually reviewed, whether observation is visual or verified specification, confidence, limitations (staging, historical photos) and review_after.
- A single listing's observation, or one matched pair, stays status "provisional" and confidence "low" until corroborated by additional independent listings or sales or by verified documents; reconcile with existing records and note conflicts.
- Never store unsupported universal pricing rules or premiums (e.g. "walkout adds X%"); store only scoped, dated, evidence-tagged observations and any matched-pair evidence with its sample. Do not store personal details, occupant information or raw MLS content/photos beyond what licensing allows. Agent approval does not make an observation proven.
- Retrieve these records in later CMAs as leads to test, and re-verify against current photos and sales.
