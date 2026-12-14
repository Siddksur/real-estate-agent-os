# Real Estate Agent Team for Grok Bot (v1.2.2)

A ready-made team of AI assistants for a working real estate agent. You get a **Chief of Staff** who runs your day and manages seven specialists:

| Agent | What it does for you |
|---|---|
| Chief of Staff | Morning and evening briefings, email and calendar triage, keeps priorities straight, manages the other agents for you. |
| CRM Opportunities | Finds buyers, sellers and referrals hiding in your CRM, scores them, and suggests who to re-engage. |
| Content & Social | Weekly content plan, reel ideas, scripts, captions and posting schedule for your market. |
| Marketing Manager | Client events, postcards, print vendors and your brokerage's marketing programs. |
| Listing Coordinator | Listing side of your business: property and MLS history, listing-appointment research, quick and full CMAs with pricing scenarios, street, building and neighbourhood intelligence, competition and stale-listing reviews, seller reports. Read-only on the MLS; it learns from your corrections and real sale outcomes. |
| Deals Coordinator | Every active deal on one deadline-first list: conditions/contingencies, deposits, closings and missing paperwork. |
| Deal of the Week | Each week finds one real below-market home in your market and builds a curiosity email to your list, as a draft for your approval. |
| Video Editor | Turns your raw phone footage into finished vertical reels with captions. |

**Nothing goes out without you.** Every agent drafts; you approve every email, text, post and campaign.

## How it works

1. You open the template link. The setup assistant first checks it can read this repository, and stops there if it can't.
2. The same assistant interviews you with click-to-answer question cards (16 cards plus up to 7 short typed questions, about 11 to 16 minutes, can be split over two sittings) and reads your recent work email to learn your business. It asks every question itself and creates no team members until the questions are done.
3. It reads this repository, installs the skills, creates your Chief of Staff and the specialists you chose, connects your accounts, and sets up your reminders.
4. It runs a test and gives you an honest install report: what works, what is skipped, and what needs one click from you.

After that you talk to your Chief of Staff. Tell it things like *"Have Content & Social send me new reel ideas for my market every Sunday at 5pm"* and it arranges it with the right agent and confirms back to you.

## What you need

- A Grok Bot account.
- Access to this private repository (accept the invite you were sent).
- Your work email and calendar (Gmail/Google Workspace or Outlook).
- Optional but recommended: your CRM (Follow Up Boss, HighLevel or another), your MLS login, your Google Drive deal folders, your social accounts.
- Deal of the Week (if you choose it): your MLS login plus an email-campaign tool (for example your CRM's email campaigns). If the tool can't create draft campaigns, you get the finished email to paste.
- Video Editor (if you choose it): no paid accounts needed (no HeyGen or ElevenLabs). It edits your own footage with free tools installed on your assistant's computer during setup.
- One manual step: create a sidebar section named **Real Estate Team** before install (the setup assistant will remind you).

## Updates

New versions are announced in CHANGELOG.md. Updates keep your answers: you are never re-interviewed for things you already told it.

**Already installed an earlier version? To get the Listing Coordinator (v1.2.0) and any future agent:**
1. Open your setup assistant (or your Chief of Staff) and say: **"update my real estate team"**.
2. It checks it can read this repository, compares your installed version with the latest and tells you what is new in a few lines. You tap **Yes, update**.
3. It asks only the new questions, as tap-to-answer cards (a handful for the Listing Coordinator). Everything you answered before is kept.
4. It adds only what is new: the new skill, the new agent (it appears in the same sidebar section and stays silent, with no welcome message), and a short addition to your Chief of Staff, Deals Coordinator and Marketing Manager so they know about it. Your existing agents are never deleted or recreated, and their routines are not touched.
5. It runs a read-only check and tells you what is done and what needs one tap from you. If the platform cannot edit an existing agent, it either asks that agent to save the new text or gives you the exact text to paste.
6. Keep using your Chief of Staff as your one point of contact; it routes listing and CMA requests to the new agent. A weekly listing scan exists but stays off until you ask for it.

The technical version for the bot is in UPDATE.md, and each release has an update pack in updates/.

## Repository map

| Path | Purpose |
|---|---|
| INSTALL.md | Step-by-step install, written for a bot to follow |
| UPDATE.md | How a bot updates an existing install, including adding a new agent |
| updates/ | One update pack per version: what to ask, install and add to existing agents |
| manifest.yaml | Machine-readable list of agents, skills, routines and connectors |
| agents/ | One spec per agent: role, instructions template, skills, routines, connectors, handoffs |
| skills/ | The know-how, one SKILL.md per skill |
| routines/ | Routine templates with cadence placeholders |
| onboarding/ | The 8-stage interview as question cards, answers schema, client profile format |
| integrations/ | Guides for email, calendar, CRMs, MLS, Drive and social channels |
| templates/ | Front-door bot, content and brand templates |
| toolchain/ | Install script for the video editing tools |
| tests/ | Post-install verification and smoke test |

## Privacy

This kit contains no customer data. Your answers live in your own account (your assistant's memory and a client profile file on your assistant's computer). See LICENSE.md for terms.
