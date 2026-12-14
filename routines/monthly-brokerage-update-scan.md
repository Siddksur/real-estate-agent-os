# Routine template: Monthly brokerage marketing scan

| Field | Value |
|---|---|
| Owner agent | Marketing Manager |
| Schedule | `{{brokerage_scan_cron}} (default 0 9 5 * *)` (timezone {{timezone}}) |
| Timing | flexible |
| Filled from | brokerage_name |

## How it is created
The Chief of Staff delegates it with re-cos-delegation (or creates it on itself if it is the owner). The owner agent calls UpdateRoutine with action create, the name below, the schedule above, the timing, and the prompt below with placeholders filled. If a routine with the same name exists, it updates that one instead.

## Name
Monthly brokerage marketing scan

## Prompt
Using the skill re-marketing-ops, scan {{work_email}} for this month's marketing emails from {{brokerage_name}} and marketing vendors. Summarize what matters, deadlines, free materials worth using and anything needing a decision, in under 12 lines, for {{agent_first_name}}. Read-only.
