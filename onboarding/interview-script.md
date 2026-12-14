# Interview script (8 stages, click-to-answer cards)

Run with the skill re-onboarding-interview, on the installing bot only (the original bot the client talks to). The installing bot asks every question itself. It creates no agents, installs no routines and messages no other agent until the interview is complete or the client explicitly skips the remaining questions.

Length (full team, all stages): **16 question cards and up to 7 short typed questions**, about 85 taps plus a few typed lines. **About 11 to 16 minutes** for most clients (plus reading the email-scan summary). Clients who choose fewer helpers skip the matching cards. It can pause and resume.

## How to ask

**Question cards.** Use the platform's question-card tool (Grok Bot's SendQuestion). A card holds 1 to 8 questions; the client steps through them and submits once. Each question has 1 to 6 options with short one-line labels. `multiSelect` shows checkboxes (pick all that apply). `allowCustom` adds a free-text box. Every step has a **Skip** button. There are no sliders or number-only fields, so numbers are asked as ranges with `allowCustom` for an exact number. **Sending a card ends your turn**; the answers come back as the client's next message. Before each card, send one short line ("Next: your reminders and briefing times.").

**Typed questions.** Only for answers that must be typed (names, addresses, market) and for open questions (struggles, disliked tasks, content ideas, brand voice). Ask them in plain text, one sentence, one at a time.

**Flags.** `MS` = multiSelect true. `AC` = allowCustom true. `when:` = ask only if that helper is in `enabled_agents` (or a CRM exists). Drop questions whose answer is already known from an earlier answer or the email scan, or confirm the known value as the first option ("Yes: Example Realty").

## Parsing replies

The reply lists each question with the chosen label(s) or typed text.

| Reply | What to save |
|---|---|
| One option chosen | The stored value shown for that option in the card (often the label itself). |
| Several options (MS) | A list of the stored values. |
| Custom text typed (AC) | The typed text, cleaned up. For range questions: store the range label that contains the number in the main field, and the number in the `*_exact` field. If the typed text is not a number, store it as written. |
| Option plus custom text | Keep both, custom text wins where they conflict. |
| **Skip** | Use the field's `default` from answers.schema.yaml. If the default is empty and the field matters (name, brokerage, market, timezone, CRM), ask again once at the end of the stage, as one typed sentence; if skipped again, write `(not provided)` and log it. Optional fields: write the default or `(not provided)`. |
| Whole card dismissed or ignored | Ask once whether to continue; if the client says "skip the rest", apply Skip to every remaining question and finish the interview. |
| Answer mentions something outside the question | Record it in the matching field anyway (clients often answer ahead). |

Save after every card or typed answer: to `re-team/client-profile.yaml` and, for fields marked `memory: yes`, one short memory fact.

## Fallback: no question-card tool

If SendQuestion (or an equivalent card tool) is not available, ask the same questions **one at a time in plain text**, with the options as a numbered list and "or type your answer" (and "pick all that apply, e.g. 1, 3" for MS questions). Typed questions stay as written. Parse the number(s) or the typed text the same way; "skip" means the same as the Skip button.

---

## Typed T1 (start). Name
"What's your full name, and what should your assistants call you?"
Saves: `agent_full_name`; `agent_first_name` (the name they want to be called, else the first word of the full name).

## Card 1. Stage 1: You and your business

| Q | Prompt | Type | Options (stored value) | Saves to |
|---|---|---|---|---|
| 1.1 | How do you sign off emails to clients? | single, AC | First name / Full name / Team name / I'll type it (typed text) | `signoff_name` |
| 1.2 | Do you work under a team name? | single, AC | No, just my name (→ `agent_full_name`) / I'll type the team name | `team_name` |
| 1.3 | How long have you been in real estate? | single, AC | Under 2 years / 2 to 5 years / 5 to 10 years / 10+ years | `years_in_business` (range label); exact number → `years_in_business_exact` |
| 1.4 | How big is your team, counting you? | single, AC | Just me / 2 people / 3 to 5 people / 6 or more | `team_size` (range label); exact → `team_size_exact` |
| 1.5 | Who else helps you? | MS, AC | Admin or assistant / Transaction coordinator / Partner agents / Buyer or showing agents / Marketing help / Nobody else | `team_members` |
| 1.6 | Deals closed in the last 12 months? | single, AC | 0 to 5 / 6 to 12 / 13 to 24 / 25 to 50 / More than 50 | `deals_closed_range`; exact → `deals_closed_exact` |
| 1.7 | Deals active right now (listed or under contract)? | single, AC | None / 1 to 2 / 3 to 5 / 6 to 10 / More than 10 | `deals_active_range`; exact → `deals_active_exact` |
| 1.8 | Which parts of your pipeline should the team track? | MS, AC | Active buyers / Active listings / Deals under contract / My team members' deals | `deal_scope` |

After saving 1.6 and 1.7, write `deal_volume` = "<closed> closed last 12 months, <active> active" (add the exact numbers in brackets when typed).
After saving 1.4 and 1.5, append the roles to `team_members` as "<size>; <roles>".

## Typed T2. Brokerage
"Which brokerage are you with, what exact wording must appear in your ads, and what office address should go in email footers?"
Saves: `brokerage_name`, `brokerage_legal_line` (same as brokerage name if not given), `brokerage_address`.

## Typed T3. Market
"What market do you serve, and which neighbourhoods or towns matter most?"
Saves: `market_name`, `market_areas`.

## Card 2. Stage 1: Where you work

| Q | Prompt | Type | Options (stored value) | Saves to |
|---|---|---|---|---|
| 2.1 | Which country do you work in? | single, AC | Canada / United States / Other (type it) | `jurisdiction` (part 1) |
| 2.2 | Which province or state? | single, AC | I'll type it / Not sure (→ ask once later as a typed sentence) | `jurisdiction` (part 2: "country, region") |
| 2.3 | Which timezone are you in? | single, AC | Same as my location (use the timezone for the country and region above; if unknown, treat as Skip unless typed) / Eastern / Central / Mountain / Pacific / Other (type it) | `timezone` (IANA name, e.g. America/Denver) |

If 2.1 and 2.3 arrive together and disagree, keep 2.3.

## Card 3. Stage 2: Email and calendar

| Q | Prompt | Type | Options (stored value) | Saves to |
|---|---|---|---|---|
| 3.1 | Which email do you use for real estate work? | single, AC | Gmail (personal) / Google Workspace / Outlook.com / Microsoft 365 / Other (type the address or provider) | `email_provider`; `work_email` from custom text if typed |
| 3.2 | May I read your recent work email to learn your business? I only read; nothing is sent or changed. | single | Yes, last 12 months / Only the last 3 months / No | `email_scan_permission` |
| 3.3 | Anything I should not read? | single, AC | Nothing, read it all / Skip a personal label or folder (type it) / Skip certain people (type them) | `scan_exclusions` |
| 3.4 | Which calendar holds your appointments? | single, AC | Same account as my work email / A different account (type it) | `calendar_account` |
| 3.5 | How long are your usual meetings? | single, AC | 15 minutes / 30 minutes / 45 minutes / 60 minutes / It varies (→ 30) | `default_meeting_minutes` |

If `work_email` is still empty after 3.1, it is learned when the email connector is connected (INSTALL.md Step 9); until then store `(learned at connect)`.
Then, if allowed, offer the email connector and run the scan (onboarding/email-scan-checklist.md).

## Card 4. Stage 2: Email-scan check (only if the scan ran)
Send the 5 to 8 bullet summary as a normal message first, then:

| Q | Prompt | Type | Options | Saves to |
|---|---|---|---|---|
| 4.1 | Is anything in that summary wrong or missing? | single, AC | Looks right / Mostly, with corrections (type them) | `email_scan_summary` |
| 4.2 | Where do your leads mostly come from? | MS, AC | Referrals and past clients / Online portals / Social media / Ads / Open houses / My website or sphere | memory fact "Lead sources: ..." and appended to `email_scan_summary` |

## Typed T4 and T5. Struggles and disliked tasks (ask before Card 5, one at a time)
- T4: "What are you struggling with most in the business right now?" → `pain_points`
- T5: "Which tasks do you dislike doing?" → `dislikes`

## Card 5. Stage 3: Time sinks and helper choice

Before the card, if typed questions T4 and T5 were answered, name the helpers you suggest in the one-line intro.

**What each helper needs.** Before sending Card 5, send this note as a normal message (plain words, as written):

> Before you pick, here's what each helper needs. Chief of Staff (always included) needs your email and calendar. CRM Opportunities needs a CRM. Deal of the Week needs your MLS login and an email-campaign tool (for example your CRM's email campaigns). Listing Coordinator works best with your MLS login; without one it can work from listings you export. Deals Coordinator uses your email and, ideally, your deal folders (Google Drive, Dropbox or similar). Content & Social and Marketing Manager use your email; connecting social accounts for posting is optional. Video Editor needs no paid accounts (no HeyGen or ElevenLabs): it edits your own footage with free tools installed on my computer; if those can't be installed, I'll tell you and it will be limited.

| Q | Prompt | Type | Options (stored value) | Saves to |
|---|---|---|---|---|
| 5.1 | What takes up most of your time in a normal week? | MS, AC | Lead follow-up / Deal paperwork / Email and admin / Social media and content / Showings and driving / Marketing and events | `time_sinks` |
| 5.2 | Which helpers for leads, listings and deals? Chief of Staff is always included. | MS | CRM Opportunities / Listing Coordinator / Deals Coordinator / Deal of the Week | `enabled_agents` (keys crm, listing, deals, dotw) |
| 5.3 | Which helpers for content and marketing? | MS | Content & Social / Marketing Manager / Video Editor (no paid accounts needed) (→ video) | `enabled_agents` (keys content, marketing, video; merge with 5.2 into one list) |

**If Video Editor was chosen** (in 5.3), send this note as a normal message right after Card 5, before Card 6:

> Quick note on Video Editor: it turns your phone footage into captioned vertical reels using free editing tools on my computer. You don't need HeyGen, ElevenLabs or any other paid video account. During setup I'll install and test those tools and tell you the result. You'll send footage by uploading it in chat or sharing a Drive link.

## Card 6. Stage 4: Briefings and reminders

| Q | Prompt | Type | Options (stored value) | Saves to |
|---|---|---|---|---|
| 6.1 | When should your morning briefing arrive? | single, AC | 6:30 AM / 7:00 AM / 7:30 AM / 8:00 AM / 9:00 AM / No morning briefing (→ none) | `briefing_time` |
| 6.2 | On which days? | single, AC | Weekdays / Every day / Monday to Saturday | `briefing_days` |
| 6.3 | A short "tomorrow" briefing in the evening? | single, AC | No thanks (→ none) / Yes, 7:30 PM / Yes, 8:30 PM / Yes, 9:00 PM | `evening_briefing_time` |
| 6.4 | Beyond briefings, how often do you want reminders? | single, AC | Only urgent items / A few a day / Whenever something comes up | `reminder_frequency` |
| 6.5 | Quiet hours, when the team should not message you? | single, AC | 9 PM to 7 AM / 8 PM to 8 AM / 10 PM to 6 AM / No quiet hours (→ none) | `quiet_hours` |

## Card 7. Stage 4: Deal deadline digest (when: deals)

| Q | Prompt | Type | Options (stored value) | Saves to |
|---|---|---|---|---|
| 7.1 | When should your deal deadline digest arrive? | single, AC | Weekdays 8 AM (→ 8:00 AM, weekdays) / Daily 8 AM (→ 8:00 AM, daily) / Mondays 8 AM (→ 8:00 AM, Mondays) / Weekdays 7 AM (→ 7:00 AM, weekdays) | `digest_time`, `digest_days` |
| 7.2 | How many days ahead should I warn you about a deadline? | single, AC | 1 day / 2 days / 3 days / 5 days / 7 days | `deadline_warning_days` (number) |

## Card 8. Stage 5: Filming and content (when: content or video; questions marked content only when content)

| Q | Prompt | Type | Options (stored value) | Saves to |
|---|---|---|---|---|
| 8.1 | Which days do you usually film? | MS, AC | Monday / Tuesday / Wednesday / Thursday / Friday / Weekend (type a time if you like) | `filming_slots` (days part) |
| 8.2 | What time of day? | single, AC | Early morning / Late morning / Afternoon / Evening / I don't film yet (→ none) | `filming_slots` (time part; combine as "Tuesday, Thursday, late morning") |
| 8.3 | What do you usually film? | MS, AC | Talking to camera / Property tours / Market updates / Client stories / I don't film yet | `video_types` |
| 8.4 | Any topics content should avoid? (content) | MS, AC | Politics / Interest-rate predictions / Competitor agents / Nothing in particular (→ none) | `topics_to_avoid` |
| 8.5 | What kinds of content do you want? (content) | MS, AC | Market updates / Listing and sold posts / Buyer and seller tips / Neighbourhood spotlights / Personal or behind the scenes / Client stories | memory fact "Content types wanted: ..." and appended to `posting_schedule` as "; types: ..." |

## Typed T6 and T7. Brand voice and content ideas (when: content)
- T6: "What do you want to be known for, and how would you describe your voice?" → `brand_voice`
- T7: "Any content ideas you already have in mind?" → `content_ideas_seed`

## Card 9. Stage 5: Posting schedule and brand (when: content, video or dotw; posting questions only when content)

| Q | Prompt | Type | Options (stored value) | Saves to |
|---|---|---|---|---|
| 9.1 | How many posts a week? | single, AC | 1 a week / 2 a week / 3 a week / 4 to 5 a week / Daily | `posting_schedule` (range label); exact → `posts_per_week_exact` |
| 9.2 | On which platforms? | MS, AC | Instagram Reels / TikTok / YouTube Shorts / Facebook / LinkedIn | `video_platforms` |
| 9.3 | When should your weekly content plan reach you? | single, AC | Sunday 5 PM / Sunday evening / Monday 8 AM / Friday afternoon | `plan_day`, `plan_time` |
| 9.4 | Do you have a logo? | single | Yes, I'll send the file here / No logo yet / Later | `logo_file` (path once received, else "none yet" or "later") |
| 9.5 | Brand colours? | single, AC | Navy and white / Black and white / Not sure, keep it neutral / Type my colours or hex codes | `brand_colors`; `brand_accent_color` (hex if given, else default) |
| 9.6 | Brand fonts? | single, AC | Not sure, use defaults (→ Helvetica, Arial) / I'll type them | `brand_fonts` |

## Card 10. Stage 6: Social channels (when: content)

| Q | Prompt | Type | Options (stored value) | Saves to |
|---|---|---|---|---|
| 10.1 | Which social accounts do you have? | MS, AC | Instagram / Facebook Page / TikTok / YouTube / LinkedIn / None yet | `social_channels` |
| 10.2 | Your handles, if you'd like them saved? | single, AC | Skip, I'll share later / Type them (e.g. IG @handle) | `social_channels` (append handles) |
| 10.3 | Which should I help connect after setup? | MS, AC | Instagram / Facebook Page / TikTok / YouTube / LinkedIn / None for now | `social_connect_now` |
| 10.4 | Any channel you don't have yet but want? I'll walk you through it. | MS | Instagram / Facebook Page / TikTok / YouTube / LinkedIn / None | `social_to_create` |
| 10.5 | Once you approve a weekly plan, may the team schedule those posts without asking again? | single | No, ask me each time (→ no) / Yes, approved plans only (→ yes) | `auto_schedule` |

## Card 11. Stage 7: CRM and campaigns

| Q | Prompt | Type | Options (stored value) | Saves to |
|---|---|---|---|---|
| 11.1 | Which CRMs do you use? Pick all that apply. | MS, AC | Follow Up Boss / HighLevel / kvCORE or BoldTrail / Lofty / Other (type it) / None | all chosen CRMs (see below) |
| 11.2 | If you use more than one, which is the main one? | single, AC | Follow Up Boss / HighLevel / kvCORE or BoldTrail / Lofty / Other or only one (type it) | `crm_primary` |
| 11.3 | Which tool sends your email campaigns? | single, AC | My main CRM / HighLevel / Mailchimp / Another tool (type it) / None | `campaign_platform` |
| 11.4 | Which tool runs your automated follow-ups? | single, AC | Same as campaigns (→ campaign_platform) / My main CRM / HighLevel / Another tool (type it) / None | `automation_platform` |
| 11.5 | What makes a lead "hot" for you? (when: crm) | MS, AC | Timeline under 3 months / Timeline under 6 months / Replied in the last 30 days / Asked about a property / Pre-approved or ready to list | `hot_lead_definition` |
| 11.6 | Reach out to past clients on home anniversaries? (when: crm) | single, AC | Yes, around 3 to 5 years (→ 3 to 5) / Yes, every year (→ every year) / No (→ none) | `anniversary_years` |

Parsing 11.1 and 11.2: `crm_primary` = 11.2's choice if it names one of the CRMs chosen in 11.1; otherwise the only CRM chosen, otherwise the first chosen. `crm_secondary` = the other chosen CRMs, comma-separated, or "none". If 11.1 is "None": both "none".

## Card 12. Stage 7: MLS and deal files (when: dotw, deals or listing; 12.3 and 12.4 only when deals)

| Q | Prompt | Type | Options (stored value) | Saves to |
|---|---|---|---|---|
| 12.1 | Which MLS do you use? | single, AC | I'll type the name / I don't have MLS access (→ none) | `mls_name` |
| 12.2 | How does the MLS sign you in? | single, AC | Password only / Password plus text code / Password plus email code / Authenticator app / Not sure | `mls_login_method` |
| 12.3 | Where do you keep deal files? (when: deals) | single, AC | Google Drive / Dropbox / OneDrive / Brokerage system / Email only | `deals_storage`; folder name from custom text → `deals_folder` |
| 12.4 | Which systems does every deal use? (when: deals) | MS, AC | Board or association forms / E-signature platform / Brokerage deal submission / Lawyer or title company portal / Not sure | `standard_forms`; the brokerage submission item also → `brokerage_deal_system` |
| 12.5 | Which website or system do you use to search the MLS? (when: dotw, deals or listing) | single, AC | Matrix / Paragon / Flexmls / Bright MLS / I'll type it / Not sure | `mls_system_name` |

The MLS name is free text, so if 12.1 is skipped or not typed, ask once at the end of the stage: "What's the name of your MLS?" If `deals_folder` is empty, ask for the folder link when connecting storage (INSTALL.md Step 9).

## Card 13. Stage 7: Deal of the Week (when: dotw)

| Q | Prompt | Type | Options (stored value) | Saves to |
|---|---|---|---|---|
| 13.1 | Which areas should Deal of the Week search? | single, AC | Same as my market areas (→ market_areas) / I'll type the areas | `dotw_areas` |
| 13.2 | Highest price to consider? | single, AC | Up to 500,000 / Up to 750,000 / Up to 1,000,000 / Up to 1,500,000 / No cap (→ none) | `dotw_price_cap` (range label); exact → `dotw_price_cap_exact` |
| 13.3 | Any areas to skip? | single, AC | None / I'll type them | `dotw_excluded_areas` |
| 13.4 | How far below comparable sales should a pick be? | single, AC | At least 3% / At least 5% / At least 10% / At least 15% | `dotw_min_discount` |
| 13.5 | Who should receive it? | single, AC | Everyone with email except agents, unsubscribed and bounced / Past clients and sphere only / I'll describe | `dotw_audience_rule` |
| 13.6 | Which day and time should the weekly scan run? | single, AC | Tuesday 8:30 AM / Wednesday 8:30 AM / Thursday 9:00 AM / Monday 8:30 AM | `dotw_day`, `dotw_time` |
| 13.7 | Where should test emails go? | single, AC | My work email (→ work_email) / I'll type another address | `dotw_test_recipient` |
| 13.8 | Do you have a booking link for the "Talk to us" button? | single, AC | No, use reply instead (→ none) / I'll type the link | `booking_link` |

## Card 14. Stage 7: Marketing (when: marketing)

| Q | Prompt | Type | Options (stored value) | Saves to |
|---|---|---|---|---|
| 14.1 | Any marketing budget guidance? | single, AC | Ask me before any spend / Small budget, propose first / I'll describe | `marketing_budget` |
| 14.2 | What kinds of client or community events do you like? | MS, AC | Client appreciation / Open houses / Seminars or webinars / Community events / None for now | `event_preferences` |

## Card 15. Stage 7: Listings and CMAs (when: listing)

| Q | Prompt | Type | Options (stored value) | Saves to |
|---|---|---|---|---|
| 15.1 | Do you list homes outside your main market areas? | single, AC | No, the same areas (→ market_areas) / Yes, nearby towns (type them) | `service_areas` |
| 15.2 | Which property types do you list most? | MS, AC | Detached or single-family / Condos or apartments / Townhouses / Multi-unit or investment / Luxury / Rural or land | `listing_property_types` |
| 15.3 | Which board or association publishes your official market statistics? | single, AC | Same as my MLS (→ mls_name) / I'll type it / Not sure (→ the MLS's public reports) | `mls_board_name` |
| 15.4 | What CMA style do you prefer? | single | Quick one-page range / Full detailed report / Quick first, full on request / Ask me each time | `cma_style` |
| 15.5 | Who sees your CMAs? | single | Just me (internal) / Internal plus a seller-friendly version / Ask me each time | `cma_audience` |
| 15.6 | How should pricing advice be shown? | single, AC | One recommended range / Three scenarios (competitive, market, aspirational) / Range, then I decide the ask | `cma_pricing_format` |

Notes: MLS name, sign-in method and MLS system are asked once on Card 12 and are not repeated here. The optional weekly listing scan is not asked; it stays off until the client asks the Chief of Staff for it. If the MLS name is still unknown after Card 12, ask once as a typed sentence.

## Card 16. Stage 8: Confirm and hand over

Before the card, send the setup summary as a normal message: each chosen agent with a one-line "Needs" entry (use the table below), starting routines with times, connectors to connect. Mention that optional routines (for example the weekly listing scan) stay off until the client asks for them.

| Q | Prompt | Type | Options (stored value) | Saves to |
|---|---|---|---|---|
| 16.1 | What would you like to call your Chief of Staff? | single, AC | Chief of Staff / I'll type a name | `cos_display_name` |
| 16.2 | Ready for me to build this setup? | single, AC | Yes, build it (→ yes) / I want changes (type them) | `install_confirmed` |
| 16.3 | Nothing is sent, posted or changed outside without your yes. OK? | single | Yes (→ always) | `approval_rule` |

**Needs per agent** (one line each, only for chosen agents):

| Agent | Needs |
|---|---|
| Chief of Staff | Your work email and calendar. |
| CRM Opportunities | Your CRM ({{crm_primary}}). |
| Content & Social | Your email for research context; web search for cited market data. Posting connector optional: otherwise "ready to post" packages. |
| Marketing Manager | Your work email (brokerage and vendor emails). |
| Deals Coordinator | Your work email and your deal folders ({{deals_storage}}), or email only. |
| Deal of the Week | Your MLS login and an email-campaign tool ({{campaign_platform}}). If the tool can't create drafts, you get the finished email to paste. |
| Video Editor | No paid accounts (no HeyGen or ElevenLabs). Free video tools installed on my computer during setup; your footage by chat upload or Drive link. |
| Listing Coordinator | Best with your MLS login (read-only); works from exports without one. |

If 16.2 asks for changes, make them in the profile, show the summary again and resend only 16.2.

## Field coverage
All 93 interview fields are asked above: 16 cards and 7 typed questions. New in v1.2.0 (Listing Coordinator): `mls_system_name`, `mls_board_name`, `service_areas`, `listing_property_types`, `cma_style`, `cma_audience`, `cma_pricing_format`. New in v1.1.0 (optional, filled only when the client types an exact number): `years_in_business_exact`, `team_size`, `team_size_exact`, `deals_closed_range`, `deals_closed_exact`, `deals_active_range`, `deals_active_exact`, `posts_per_week_exact`, `dotw_price_cap_exact`.

## Derived fields (computed, not asked)
- `briefing_cron`, `evening_briefing_cron`, `digest_cron`, `content_plan_cron`, `filming_reminder_cron`, `opportunity_report_cron`, `dotw_cron`, `brokerage_scan_cron`: from the times and days above (routines/README.md shows the conversion).
- `crm_secondary_clause`: " and " + crm_secondary, or empty.
- `cos_agent_id`, `roster`, `section_id`, `installed_version`, `install_date`: written during install.

## After the interview
The interview is complete when Card 16 is answered, or when the client explicitly says to skip the remaining questions. Then continue with INSTALL.md Step 4.
