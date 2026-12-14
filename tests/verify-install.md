# Verify install (installer, Step 12 part 1)

Also used after an update (UPDATE.md step 13): run rows 3 to 5 and 8 for the new agent.

Mark each row pass, fail or not run in re-team/install-log.md. Read-only checks only.

| # | Check | How | Pass when |
|---|---|---|---|
| 1 | Profile saved | Read re-team/client-profile.yaml | Required fields present; no secrets |
| 2 | Skills installed | List skills or read each back | Every skill for enabled agents appears |
| 3 | Agents created | Ids in the roster | One id per enabled agent |
| 4 | Roster known | Ask the Chief of Staff "list your team with ids" | Matches re-team/roster.yaml |
| 5 | Sub-agents know their manager | SendToAgent to each: "who is your Chief of Staff and how do you handle routine requests?" | Names the Chief of Staff and the set-up-and-report-back rule |
| 6 | Connectors | One read each (newest email subject, today's events, CRM contact count, deals folder listing) | Read succeeds |
| 7 | Routines | Chief of Staff's routine report | Each starting routine created or waiting for owner approval |
| 8 | Listing Coordinator peers and MLS | If created: SendToAgent "who are your Chief of Staff and your peers, and is your MLS access read-only?" | Names the Chief of Staff, the Deals Coordinator and Marketing Manager ids (or "not installed"), and says the MLS is strictly read-only |
| 9 | Video tools | install-video-tools.sh --check | All OK (only if Video Editor enabled) |
