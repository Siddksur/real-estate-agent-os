---
name: re-crm-logging
description: >-
  Use after any client communication (email, call booked, listing sent, meeting set) to make sure it is logged on the contact in the client's CRM and the pipeline stage is current.
---

# CRM logging

After any client communication:
1. Find the contact in {{crm_primary}} by email, then phone. If there is no contact, ask the owner before creating one.
2. Check whether the touch is already there (two-way email sync may have logged it). Email sync usually covers emails with existing contacts only.
3. If missing, add a contact note: date, channel, one-line summary, any promised next step.
4. Update the pipeline or stage if the touch changed it (for example, appointment booked). Bulk stage changes need approval; single updates that reflect a fact (a booked call) are fine.
5. Calls, listing sends and emails to non-contacts usually need a manual note. Some CRMs offer a "smart BCC" address that logs emails automatically; if the owner has one, it is stored in the profile as `crm_bcc_address`.

## CRM-specific notes
- HighLevel: contacts live in a sub-account (location). Notes and pipeline opportunities are per contact. Writes need an idempotency key when the connector asks for one.
- Follow Up Boss: notes via the people's timeline; email marketing events have their own endpoint (see skills/re-deal-of-the-week/reference/crm-campaign-logging.md).
- Others: see integrations/crm-other.md.

Never log sensitive personal identification or financial details in free-text notes beyond what the owner already records there.
