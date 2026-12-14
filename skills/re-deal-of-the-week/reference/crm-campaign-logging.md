# Logging a sent campaign in the CRM of record

When the campaign is sent from one tool (for example HighLevel) but the owner's system of record is another (for example Follow Up Boss), log the send so every recipient's timeline shows it, without sending again.

## Follow Up Boss (email marketing API)
- Auth: HTTP Basic with the owner's API key as username and a blank password. Read the key from the vault or an environment variable at run time; never print it or write it to a file in the kit.
- Register a Follow Up Boss "system" (X-System name and X-System-Key) with the owner's approval; send both headers on every call.
- Steps: (1) check `GET /v1/emCampaigns?originId=<tool>-<campaign id>`; if it exists, stop (already logged). (2) Dry run: look up each recipient with `GET /v1/people?email=` and report the match rate. (3) With approval: `POST /v1/emCampaigns` (name, subject, body, originId), then batched `POST /v1/emEvents` of type delivered (100 per batch), plus open and click if you have them.
- Events for emails with no matching person are skipped by Follow Up Boss; that is expected.

## Opens and clicks later
A workflow in the sending tool (email opened or link clicked) can post a webhook to an automation service that maps it to `POST /v1/emEvents`. Only build an always-on integration when the owner asks.

## Other CRMs
Add a note or activity to each recipient, or use the CRM's campaign object if it has one. Always check for an existing log first.
