# Routine template: Weekly listing competition and stale-listing scan (OPTIONAL, OFF by default)

| Field | Value |
|---|---|
| Owner agent | Listing Coordinator |
| Schedule | `{{listing_scan_cron}} (default 0 8 * * 1)` (timezone {{timezone}}) |
| Timing | flexible |
| Default state | **Not created at install.** Created only when {{agent_first_name}} asks the Chief of Staff for it (for example "turn on the weekly listing scan"). |

## How it is created
The Chief of Staff delegates it with re-cos-delegation. The Listing Coordinator calls UpdateRoutine with action create, the name below, the schedule above, the timing and the prompt below with placeholders filled. If a routine with the same name exists, it updates that one. Before creating it, the Chief of Staff asks {{agent_first_name}} which listings to watch and records them in re-team/listings/monitored.yaml (MLS number, address, asking price, date added).

## Name
Weekly listing scan

## Prompt
Using the skill re-listing-intelligence (listing-monitoring.md), review each listing in re-team/listings/monitored.yaml: current status and price versus the last baseline, new, changed or sold competing listings and strongest new sale nearby, and whether any listing looks stale (exposure, relists, price versus the direct comparables). Read-only on the MLS; never change a listing, create notifying saved searches or contact anyone. Keep the last successful baseline; if a check fails, report the gap, not "no changes". Send {{agent_first_name}} a short internal report that leads with listings needing a decision and say what is verified versus needs verification, with a one-line copy to the Chief of Staff. If the file is empty, ask the Chief of Staff which listings to watch.
