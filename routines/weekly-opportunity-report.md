# Routine template: Weekly opportunity report

| Field | Value |
|---|---|
| Owner agent | CRM Opportunities |
| Schedule | `{{opportunity_report_cron}} (default 0 9 * * 1)` (timezone {{timezone}}) |
| Timing | flexible |
| Filled from | report_day |

## How it is created
The Chief of Staff delegates it with re-cos-delegation (or creates it on itself if it is the owner). The owner agent calls UpdateRoutine with action create, the name below, the schedule above, the timing, and the prompt below with placeholders filled. If a routine with the same name exists, it updates that one instead.

## Name
Weekly opportunity report

## Prompt
Using the skill re-crm-opportunities, write the weekly opportunity report from {{crm_primary}}: new hot leads, stalled deals, people who went quiet after showing intent, past clients {{anniversary_years}} years into their home, and up to 10 personal-touch suggestions with why now. Cite each CRM record. Read-only. Send to {{agent_first_name}} and a one-line copy to the Chief of Staff.
