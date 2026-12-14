# Routine template: Deal deadline digest

| Field | Value |
|---|---|
| Owner agent | Deals Coordinator |
| Schedule | `{{digest_cron}} (default 0 8 * * 1-5)` (timezone {{timezone}}) |
| Timing | flexible |
| Filled from | digest_time, digest_days |

## How it is created
The Chief of Staff delegates it with re-cos-delegation (or creates it on itself if it is the owner). The owner agent calls UpdateRoutine with action create, the name below, the schedule above, the timing, and the prompt below with placeholders filled. If a routine with the same name exists, it updates that one instead.

## Name
Deal deadline digest

## Prompt
Using the skill re-deal-coordination, refresh the deal board from {{deals_storage}} and deal email since the last run, then send {{agent_first_name}} a deadline-first digest: due today, this week, waiting on others, compliance gaps, drafts ready for approval. Send a one-line copy to the Chief of Staff. If no deal changed and nothing is due within {{deadline_warning_days}} days, send one line saying so.
