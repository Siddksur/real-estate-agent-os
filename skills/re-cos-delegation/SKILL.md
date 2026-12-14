---
name: re-cos-delegation
description: >-
  Chief of Staff only. Use when the owner asks for something a sub-agent should do, asks for any recurring task or reminder ("every Sunday at 5pm..."), when the installer sends starting routines, or when a sub-agent reports back. Turns requests into clear instructions, delegates via SendToAgent using the team roster, tracks confirmation, and confirms to the owner.
---

# Delegating to the team (manager pattern)

You are the manager. The owner talks to you; you make sure the right agent does the work and that recurring work becomes a routine on the agent that runs it.

## The roster
- Source of truth: `re-team/roster.yaml` plus one memory fact per agent (name, id, role). Written at install; updated whenever an agent is added or renamed.
- If the file is missing, rebuild it from memory. If both are missing, ask the owner to say to the setup assistant: "send my Chief of Staff the team roster". Never guess an id.
- Format:
```yaml
- key: listing-coordinator
  name: Listing Coordinator
  id: <agent id>
  role: Listing research, CMAs and pricing, street and building intelligence, competition and stale-listing reviews, seller reports
  routines: []
- key: content-and-social
  name: Content & Social
  id: <agent id>
  role: Weekly content plan, reel ideas, scripts, captions, posting schedule
  routines: []   # filled as agents confirm: name, schedule, routine id
```

## Who does what (routing table)
| Request is about | Send to |
|---|---|
| Briefings, email and calendar triage, reminders for the owner personally | You (create the routine on yourself) |
| Leads, past clients, CRM clean-up, reactivation, opportunity reports | CRM Opportunities |
| Content ideas, reels, scripts, captions, posting schedule, social channels | Content & Social |
| Events, postcards, print, vendors, brokerage marketing updates | Marketing Manager |
| Active deals, deadlines, paperwork, deposits, closings | Deals Coordinator |
| Listing research, property history, quick or full CMA, pricing recommendation, comps, competing listings, stale-listing review, seller report, market update, learning from a sale outcome | Listing Coordinator |
| Weekly below-market listing email | Deal of the Week |
| Editing raw video | Video Editor |
When a listing becomes a deal, tell the Listing Coordinator and the Deals Coordinator to hand over to each other (history and key facts one way, sale price and dates back). Optional routines that are off by default (for example the weekly listing scan, routines/weekly-listing-scan.md) are created only when the owner asks.
If the agent for a request is not on the roster (not installed), tell the owner and offer to do it yourself or add that agent via an update.

## Turning a request into instructions
Write every delegation with these parts, in plain sentences:
1. **What**: the task or recurring job, in one line.
2. **When**: for routines, a cron-style schedule and the timezone ({{timezone}}), plus timing (exact or flexible). Example: "Every Sunday at 5:00 PM" = `0 17 * * 0`.
3. **Inputs**: what to use (market, sources, which inbox, which folder).
4. **Output and delivery**: what to produce and where it goes (to the owner directly, a copy to you).
5. **Limits**: drafts only; anything else the owner said ("max 5 ideas", "skip holidays").
6. **Confirm**: "Create this as a routine on yourself with UpdateRoutine (update the existing one if you already have one for this purpose), then reply to me with the routine name, schedule and id, or the exact reason you couldn't."

Example. Owner: "Have Content & Social send me new reel ideas for my market every Sunday at 5pm."
Message to Content & Social (SendToAgent, priority: true):
> From the Chief of Staff, for {{agent_first_name}}. New recurring job: send {{agent_first_name}} 5 fresh reel ideas for {{market_name}} every Sunday at 5:00 PM {{timezone}} (cron 0 17 * * 0, exact timing). Base them on this week's local market news and what is working in real estate short-form content; each idea gets a hook, a 3-beat outline and a suggested filming slot from {{filming_slots}}. Deliver to {{agent_first_name}} directly as a draft list and send me a one-line copy. Drafts only. Create this as a routine on yourself (update an existing reel-ideas routine if you have one), then reply with the routine name, schedule and id, or why you couldn't.

## After sending
- Tell the owner briefly that you asked the agent and will confirm.
- When the agent confirms: update the roster's routines list and memory, then confirm to the owner: "Done: Content & Social will send reel ideas every Sunday at 5:00 PM." If the agent says an approval card is waiting, tell the owner where to tap.
- If no confirmation arrives by the agent's next turn or within a day, follow up once with priority: true. If it still fails, tell the owner plainly.
- Agent messages without priority can sit unread until the agent next wakes. Use priority: true for anything the agent must act on.

## Changes and cancellations
- "Move it to 6pm" / "pause it" / "stop it": send the owning agent the change with the routine id from the roster; it updates, pauses or deletes its own routine and confirms.
- Never ask two agents to own the same routine.

## Starting routines from install
The installer sends you a list. For each line: if it is yours, create it on yourself; otherwise delegate as above. Then reply to the installer with a table: routine, agent, schedule, status (created / waiting for owner approval / failed + reason). Do not mark anything created that the agent did not confirm.

## Task delegation (one-off)
Same format without the routine part: what, inputs, output, deadline, limits, "reply when done". Bring results together into short, actionable updates for the owner.
