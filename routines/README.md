# Routine templates

Each file is one routine. Placeholders come from the client profile. Cron fields: minute hour day-of-month month day-of-week, in the client's timezone. The install sets up the starting routines through the Chief of Staff (INSTALL.md Step 11). Afterwards the owner asks the Chief of Staff for new ones in plain language and it delegates with the same pattern.

| File | Owner | Default |
|---|---|---|
| morning-briefing.md | Chief of Staff | weekdays 7:30 AM |
| evening-tomorrow-briefing.md | Chief of Staff | daily 8:30 PM (optional) |
| deal-deadline-digest.md | Deals Coordinator | weekdays 8:00 AM |
| weekly-content-plan.md | Content & Social | Sunday 5:00 PM |
| filming-reminder.md | Content & Social | 30 min before each filming slot |
| weekly-opportunity-report.md | CRM Opportunities | Monday 9:00 AM |
| weekly-deal-of-the-week.md | Deal of the Week | Wednesday 8:30 AM |
| monthly-brokerage-update-scan.md | Marketing Manager | 5th of each month, 9:00 AM |
| weekly-listing-scan.md | Listing Coordinator | Monday 8:00 AM, **OFF by default**: created only when the owner asks the Chief of Staff |

Turning profile answers into cron: "weekdays at 7:30" = `30 7 * * 1-5`; "every day at 8:30 pm" = `30 20 * * *`; "Sundays at 5 pm" = `0 17 * * 0`; "the 5th at 9" = `0 9 5 * *`.
