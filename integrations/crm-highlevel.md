# CRM: HighLevel

## Connect
- Preferred: the HighLevel connector (search the connector catalog for "HighLevel"). The client signs in; with an agency account they pick the sub-account (location) for their real estate business. Record the location name (not secrets) in the profile.
- Operations are discovered with the connector's search, then described, then executed. Writes often need an idempotency key; generate a unique one per write.
- Some features (workflow builder, some campaign settings) are UI-only. With the client's permission, browser help can do them while the client is signed in, or the client follows written steps.

## Verify
Read one contact by search or the contact count. Log only counts.

## What the team uses
- Contacts, notes, tags, pipelines and opportunities (re-crm-logging, re-crm-opportunities).
- Email campaigns, templates, media library, trigger links, custom values, smart lists, workflows (re-deal-of-the-week).
- Conversations (reply threads) for the Deal of the Week router.

## Gotchas learned in production
- Large exports: page through the contact search and save every page immediately.
- Workflow subject filters are case-sensitive.
- Rescheduling an email campaign can wipe its audience; rebuild and recount.
- Double-brace text in campaign HTML is treated as merge fields; create campaigns from filled HTML.
- Test emails are rate-limited per location.
- Agency logins may require an email security code; with the client's permission it can be read from the inbox it goes to.

## Alternatives
No HighLevel: see crm-follow-up-boss.md or crm-other.md.
