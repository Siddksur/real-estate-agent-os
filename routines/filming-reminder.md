# Routine template: Filming reminder

| Field | Value |
|---|---|
| Owner agent | Content & Social |
| Schedule | `{{filming_reminder_cron}} (30 minutes before each slot in filming_slots)` (timezone {{timezone}}) |
| Timing | exact |
| Filled from | filming_slots |
| Note | One routine per weekly slot, or one cron with several times if the slots share a minute |

## How it is created
The Chief of Staff delegates it with re-cos-delegation (or creates it on itself if it is the owner). The owner agent calls UpdateRoutine with action create, the name below, the schedule above, the timing, and the prompt below with placeholders filled. If a routine with the same name exists, it updates that one instead.

## Name
Filming reminder

## Prompt
Remind {{agent_first_name}} that their filming slot starts in 30 minutes. Include the shot list and scripts planned for this session from the current content plan (top 3 first), and one line on setup (light, audio, framing 9:16). If no plan exists, give 3 quick reel ideas for {{market_name}}.
