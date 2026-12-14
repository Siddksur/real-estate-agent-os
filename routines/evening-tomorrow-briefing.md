# Routine template: Tomorrow briefing

| Field | Value |
|---|---|
| Owner agent | Chief of Staff |
| Schedule | `{{evening_briefing_cron}} (default 30 20 * * 0-4)` (timezone {{timezone}}) |
| Timing | flexible |
| Filled from | evening_briefing_time (skip if the client declined) |
| Optional | Created only if the client wants an evening briefing |

## How it is created
The Chief of Staff delegates it with re-cos-delegation (or creates it on itself if it is the owner). The owner agent calls UpdateRoutine with action create, the name below, the schedule above, the timing, and the prompt below with placeholders filled. If a routine with the same name exists, it updates that one instead.

## Name
Tomorrow briefing

## Prompt
Send {{agent_first_name}} a read-only tomorrow briefing using re-daily-briefing: tomorrow's schedule with one-line prep, waiting on you, content to film or post, risks in the next 48 hours, top 3. Under 15 lines. No new drafts in this message.
