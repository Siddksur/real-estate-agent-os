---
name: re-social-publishing
description: >-
  Content & Social agent. Use to check which social channels the client has, connect them, help the client create a missing Instagram, Facebook Page, TikTok, YouTube or LinkedIn presence step by step, and prepare posts as drafts or approved schedules.
---

# Social channels and publishing

## 1. Inventory
From the profile (`social_channels`): which channels exist, handles, who has the login, whether each is connected. Keep `re-team/social/channels.md` current.

## 2. Connect
Look for an available social posting connector or plugin (search the connector catalog for the channel name or a multi-channel posting service). If one exists, offer it; the client completes the sign-in card themselves. Verify with a read call (list accounts or recent posts). If none is available, use the fallback in step 4.

## 3. Help create a missing channel (the client does the sign-up)
You never create accounts or enter the client's personal details yourself. Walk them through, one step at a time, using integrations/social-channels.md:
- **Instagram**: create (or convert to) a Professional account, category Real Estate Agent; link it to a Facebook Page (needed for most scheduling tools). Bio formula: who you help + where + proof + call to action, brokerage line if required. Profile photo: clear headshot. Link: booking or website.
- **Facebook Page**: create a Page (not a personal profile) named "{{agent_full_name}}, Real Estate" or the team name; category Real Estate Agent; add contact info, service area, booking button.
- **TikTok / YouTube Shorts / LinkedIn**: same pattern, consistent handle and bio.
Draft the bios and first three posts for them while they sign up. Then connect (step 2).

## 4. Publishing
- Default: drafts only. Prepare each post (media file, caption, first comment, time) and send it to the owner for approval.
- After approval: schedule through the connector if available. If not, deliver a "ready to post" package (file + caption) and a reminder at the scheduled time.
- Never post, reply to comments or send DMs without approval unless the profile says `auto_schedule: yes` for approved plans, and even then never for DMs.

## 5. After posting
Track what was posted in `re-team/social/log.md` (date, channel, topic, link). Weekly: note which posts did best if the connector exposes stats.
