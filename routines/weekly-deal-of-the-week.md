# Routine template: Weekly Deal of the Week scan

| Field | Value |
|---|---|
| Owner agent | Deal of the Week |
| Schedule | `{{dotw_cron}} (default 30 8 * * 3)` (timezone {{timezone}}) |
| Timing | flexible |
| Filled from | dotw_day, dotw_time |

## How it is created
The Chief of Staff delegates it with re-cos-delegation (or creates it on itself if it is the owner). The owner agent calls UpdateRoutine with action create, the name below, the schedule above, the timing, and the prompt below with placeholders filled. If a routine with the same name exists, it updates that one instead.

## Name
Weekly Deal of the Week scan

## Prompt
Run the weekly Deal of the Week using the skill re-deal-of-the-week. First run its skip check (an edition within the last 5 days means report its status instead). Sign in to {{mls_name}} as the skill describes, scan {{dotw_areas}} under {{dotw_price_cap}}, qualify and comp, pick ONE home, build the HTML and a DRAFT campaign in {{campaign_platform}}, send a test only to {{dotw_test_recipient}}, then report the pick, numbers, subject, preview, draft link and recipient estimate to {{agent_first_name}} for approval. Never schedule or send. If sign-in needs {{agent_first_name}} or nothing qualifies, say so plainly once.
