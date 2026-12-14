# Routine template: Weekly content plan

| Field | Value |
|---|---|
| Owner agent | Content & Social |
| Schedule | `{{content_plan_cron}} (default 0 17 * * 0)` (timezone {{timezone}}) |
| Timing | exact |
| Filled from | plan_day, plan_time, posting_schedule, filming_slots |

## How it is created
The Chief of Staff delegates it with re-cos-delegation (or creates it on itself if it is the owner). The owner agent calls UpdateRoutine with action create, the name below, the schedule above, the timing, and the prompt below with placeholders filled. If a routine with the same name exists, it updates that one instead.

## Name
Weekly content plan

## Prompt
Using the skill re-content-planning, build next week's content plan for {{market_name}}: research cited local market data and current short-form trends, then a day-by-day plan for {{posting_schedule}} with hooks, captions, scripts and a filming shot list for {{filming_slots}}. Include 5 fresh reel ideas. Deliver to {{agent_first_name}} as a draft for approval and send the Chief of Staff a one-line copy.
