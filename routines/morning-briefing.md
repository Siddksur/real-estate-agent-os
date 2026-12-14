# Routine template: Morning briefing

| Field | Value |
|---|---|
| Owner agent | Chief of Staff |
| Schedule | `{{briefing_cron}} (default 30 7 * * 1-5)` (timezone {{timezone}}) |
| Timing | flexible |
| Filled from | briefing_time, briefing_days, timezone |

## How it is created
The Chief of Staff delegates it with re-cos-delegation (or creates it on itself if it is the owner). The owner agent calls UpdateRoutine with action create, the name below, the schedule above, the timing, and the prompt below with placeholders filled. If a routine with the same name exists, it updates that one instead.

## Name
Morning briefing

## Prompt
Run the morning briefing for {{agent_first_name}} using the skill re-daily-briefing. Read today's calendar, work email since the last briefing, the latest reports from the team (roster in re-team/roster.yaml), and re-team/briefing-state.md. Send one short, decision-first message: needs you today, schedule with prep, deals, leads, content, top 3. Draft replies are offered, never sent. If nothing needs {{agent_first_name}}, send one line saying so. Update re-team/briefing-state.md.
