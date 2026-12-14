# Interview script (8 stages)

Run with the skill re-onboarding-interview. **One question at a time.** Offer the choices as tap-able options and always allow a typed answer. Skip a question when `when` names an agent the client did not choose, or when the answer is already known (from an earlier answer or the email scan; then confirm instead of asking). Save each answer to re-team/client-profile.yaml and memory (fields marked memory in answers.schema.yaml).

Length: up to 49 questions; most clients answer 32 to 40 because of skips. About 35 to 45 minutes, and it can pause and resume.

## Stage 1. Business basics
Warm-up. Who they are and where they work.

| # | Ask (one at a time) | Choices | Saves to | Fills |
|---|---|---|---|---|
| 1 | What's your full name, and what should your assistants call you? |  | `agent_full_name`, `agent_first_name` | Placeholders in every agent; memory. |
| 2 | How do you sign off emails to clients? (for example just your first name) | First name | Full name | Other | `signoff_name` | Deal of the Week and draft replies sign-off. |
| 3 | Do you work under a team name? If so, what is it? |  | `team_name` | All agent instructions, email footers, video end card. Default: your full name. |
| 4 | Which brokerage are you with, and what exact name and wording must appear in your ads? |  | `brokerage_name`, `brokerage_legal_line` | Agent instructions, content compliance line, email footers, video end card; memory. |
| 5 | What office address should appear in email footers? |  | `brokerage_address` | Deal of the Week footer (anti-spam laws usually require a postal address). |
| 6 | Which country and province or state do you work in? |  | `jurisdiction` | Advertising, anti-spam and deal compliance rules; holiday calendar for deadline math; memory. |
| 7 | What market do you serve, and which neighbourhoods or towns matter most? |  | `market_name`, `market_areas` | Content research, CRM scoring, Deal of the Week areas; memory. |
| 8 | Which timezone are you in? (I'll suggest one from your location) |  | `timezone` | Every routine schedule. |
| 9 | How long have you been in real estate? | Under 2 years | 2 to 5 | 5 to 10 | 10+ | `years_in_business` | Chief of Staff context and tone; memory. |
| 10 | Do you work solo or with a team? Who else helps (admin, partner agents, marketing)? |  | `team_members` | Deals scope (whose deals to track), briefing context; memory (roles only). |
| 11 | Roughly how many deals did you close in the last 12 months, and how many are active right now? |  | `deal_volume` | Depth of CRM mining and deal board; memory. |
| 12 | Tell me about your current pipeline: active buyers, listings, and deals under contract. Which of these should I track? |  | `deal_scope` | Deals Coordinator scope; first briefing; memory. |

## Stage 2. Email scan
Learn the business from the inbox instead of asking.

| # | Ask (one at a time) | Choices | Saves to | Fills |
|---|---|---|---|---|
| 13 | Which email account do you use for real estate work? (Gmail/Google Workspace or Outlook) |  | `work_email`, `email_provider` | Email connector (client signs in on the connect card); every agent that reads mail. |
| 14 | May I read the last 12 months of that inbox to learn your business? I only read; nothing is sent or changed. | Yes | Only the last 3 months | No | `email_scan_permission` | Whether the scan runs. |
| 15 | Is there anyone or anything I should not read? (for example a personal label or a family member) |  | `scan_exclusions` | Scan filter; memory. |
| 16 | (After the scan) Here's what I learned: [5 to 8 bullets]. Is anything wrong or missing? |  | `email_scan_summary` | Memory: brokerage contacts, vendors, lead sources, active deals, brand voice. Suggests answers for later questions. |
| 17 | Which calendar holds your appointments? And how long are your usual meetings? | 15 | 30 | 60 minutes | `calendar_account`, `default_meeting_minutes` | Calendar connector; triage and invite drafts. |

## Stage 3. Pain points and time sinks
What to take off their plate first.

| # | Ask (one at a time) | Choices | Saves to | Fills |
|---|---|---|---|---|
| 18 | What are you struggling with most in the business right now? |  | `pain_points` | Chief of Staff priorities; first briefing; memory. |
| 19 | What takes up most of your time in a normal week? |  | `time_sinks` | Which agents and routines to turn on first; memory. |
| 20 | Which tasks do you dislike doing? |  | `dislikes` | Chief of Staff instructions (what to take over); memory. |
| 21 | Based on that, I suggest these helpers: [list]. Which do you want? | CRM Opportunities | Content & Social | Marketing Manager | Deals Coordinator | Deal of the Week | Video Editor (multi-select; Chief of Staff always included) | `enabled_agents` | Which agents, skills and routines get installed. |

## Stage 4. Reminder cadence
How and when they want to hear from the team.

| # | Ask (one at a time) | Choices | Saves to | Fills |
|---|---|---|---|---|
| 22 | When should your morning briefing arrive, and on which days? | Weekdays 7:30 AM | Every day 7:30 AM | Weekdays 8:00 AM | Other | `briefing_time`, `briefing_days` | morning-briefing routine (briefing_cron). |
| 23 | Would you like a short 'tomorrow' briefing in the evening? If so, what time? | Yes, 8:30 PM | Yes, other time | No | `evening_briefing_time` | evening-tomorrow-briefing routine (evening_briefing_cron) or skipped. |
| 24 | Beyond briefings, how often do you want reminders? | Only urgent | A few a day | Whenever something comes up | `reminder_frequency` | Chief of Staff instructions. |
| 25 | Any quiet hours when the team should never message you? |  | `quiet_hours` | All agents' instructions; routine times avoid them. |
| 26 | (If Deals Coordinator) When should the deal deadline digest arrive, and how many days ahead should I warn you about deadlines? *(when: deals)* | Weekdays 8 AM, 3 days | Daily 8 AM, 2 days | Mondays only | `digest_time`, `digest_days`, `deadline_warning_days` | deal-deadline-digest routine (digest_cron); Deals instructions. |

## Stage 5. Filming time and content plan
Only if Content & Social or Video Editor was chosen.

| # | Ask (one at a time) | Choices | Saves to | Fills |
|---|---|---|---|---|
| 27 | When do you set aside time to film content? (days and times) *(when: content|video)* |  | `filming_slots` | filming-reminder routine; content plan batches filming into these slots. |
| 28 | What do you usually film? *(when: content|video)* | Talking to camera | Property tours | Both | I don't film yet | `video_types` | Video Editor workflow (ghost-editor for talking head); content formats. |
| 29 | What do you want to be known for, and how would you describe your voice? *(when: content)* |  | `brand_voice` | Content & Social instructions; memory. |
| 30 | Any topics or styles content should avoid? *(when: content)* |  | `topics_to_avoid` | Content & Social instructions. |
| 31 | Any content ideas you already have in mind? I'll have Content & Social build on them. *(when: content)* |  | `content_ideas_seed` | Memory; first weekly plan. |
| 32 | How many posts a week, on which platforms, and when should the weekly plan reach you? *(when: content)* | 3 a week, plan Sunday 5 PM | 5 a week, plan Sunday 5 PM | Other | `posting_schedule`, `video_platforms`, `plan_day`, `plan_time` | weekly-content-plan routine (content_plan_cron); Content instructions. |
| 33 | Do you have a logo, brand colours and fonts? You can send the logo file here. *(when: content|video|dotw)* |  | `logo_file`, `brand_colors`, `brand_accent_color`, `brand_fonts` | Video house style, Deal of the Week template, content templates. |

## Stage 6. Social channels
Connect what exists; help create what doesn't.

| # | Ask (one at a time) | Choices | Saves to | Fills |
|---|---|---|---|---|
| 34 | Which social accounts do you have, and what are the handles? (Instagram, Facebook Page, TikTok, YouTube, LinkedIn) *(when: content)* |  | `social_channels` | Content & Social instructions; re-team/social/channels.md. |
| 35 | Which of these should I connect now? You'll sign in yourself on the card. *(when: content)* |  | `social_connect_now` | Social connector(s) (integrations/social-channels.md). |
| 36 | Is there a channel you don't have yet but want? I'll walk you through setting it up. *(when: content)* |  | `social_to_create` | Setup task for Content & Social after install (re-social-publishing step 3). |
| 37 | Once you approve a weekly plan, may the team schedule those posts without asking again for each one? *(when: content)* | No, ask me each time | Yes, approved plans only | `auto_schedule` | Content & Social instructions (default no). |

## Stage 7. CRM, MLS and deals
Systems the agents work in.

| # | Ask (one at a time) | Choices | Saves to | Fills |
|---|---|---|---|---|
| 38 | Which CRM do you use? If more than one, which is the main one? | Follow Up Boss | HighLevel | kvCORE/BoldTrail | Lofty | Other | None | `crm_primary`, `crm_secondary` | CRM connector; CRM Opportunities and logging. |
| 39 | Which tool sends your email campaigns and automations? | My CRM | HighLevel | Mailchimp | Other | None | `campaign_platform`, `automation_platform` | Deal of the Week sending, reactivation recommendations. |
| 40 | What makes a lead 'hot' for you? And do you reach out to past clients on home anniversaries? *(when: crm)* |  | `hot_lead_definition`, `anniversary_years` | CRM scoring weights; weekly-opportunity-report routine (opportunity_report_cron, default Monday 9 AM). |
| 41 | Which MLS do you use, and how does it sign you in? (password only, text code, email code, authenticator app) *(when: dotw|deals)* |  | `mls_name`, `mls_login_method` | MLS vault login (client saves it); integrations/mls.md code handling. |
| 42 | Where do you keep deal files? (Google Drive, Dropbox, OneDrive, a brokerage system) *(when: deals)* |  | `deals_storage`, `deals_folder` | Drive or storage connector; Deals instructions. |
| 43 | Which standard forms and brokerage systems does every deal use? (for example your board's offer forms, e-signature, the brokerage's deal-submission system) *(when: deals)* |  | `standard_forms`, `brokerage_deal_system` | Deals compliance checklist. |
| 44 | For Deal of the Week: which areas, what price cap, and any areas to skip? *(when: dotw)* |  | `dotw_areas`, `dotw_price_cap`, `dotw_excluded_areas`, `dotw_min_discount` | Deal of the Week criteria (minimum discount default 5%). |
| 45 | Who should get it, which address gets the test, which day and time should the scan run, and what's your booking link? *(when: dotw)* | Everyone with email except agents, unsubscribed and bounced | Custom | `dotw_audience_rule`, `dotw_test_recipient`, `dotw_day`, `dotw_time`, `booking_link` | weekly-deal-of-the-week routine (dotw_cron); campaign audience; template button. |
| 46 | (If Marketing Manager) Any marketing budget guidance, and what kinds of client or community events do you like? *(when: marketing)* |  | `marketing_budget`, `event_preferences` | Marketing instructions; monthly-brokerage-update-scan routine (default 5th, 9 AM). |

## Stage 8. Confirm and hand over
Read back and get the go-ahead.

| # | Ask (one at a time) | Choices | Saves to | Fills |
|---|---|---|---|---|
| 47 | What would you like to call your Chief of Staff? | Chief of Staff | Other name | `cos_display_name` | Agent name. |
| 48 | Here's your setup: [agents, routines with times, connectors]. Anything to change before I build it? |  | `install_confirmed` | Go-ahead for INSTALL.md Step 3. |
| 49 | One last check: nothing is sent, posted or changed outside without your yes. OK? | Yes | `approval_rule` | Confirms re-draft-and-approve (always on). |

## Derived fields (computed, not asked)
- `briefing_cron`, `evening_briefing_cron`, `digest_cron`, `content_plan_cron`, `filming_reminder_cron`, `opportunity_report_cron`, `dotw_cron`, `brokerage_scan_cron`: from the times and days above (routines/README.md shows the conversion).
- `crm_secondary_clause`: " and " + crm_secondary, or empty.
- `cos_agent_id`, `roster`, `section_id`, `installed_version`, `install_date`: written during install.

## After the interview
Read back the summary (question 48), then continue with INSTALL.md Step 3.
