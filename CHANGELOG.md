# Changelog

All notable changes. Versions follow semantic versioning: MAJOR (breaking, re-install agents), MINOR (new skills or fields, may ask new interview questions), PATCH (fixes and wording).

## 1.2.2

### Changed
- **Helper requirements shown before choosing.** Before Card 5 the interview now sends a "What each helper needs" note covering all eight agents. Card 5.3 labels the option "Video Editor (no paid accounts needed)". If Video Editor is chosen, a short note after Card 5 says it uses free tools on the assistant's computer, needs no HeyGen, ElevenLabs or other paid video account, and takes footage by chat upload or Drive link.
- **Needs per agent.** The Card 16 setup summary and INSTALL.md Step 4 list a one-line "Needs" entry for each chosen agent.
- **Video tools at install.** INSTALL.md Step 10 copies `toolchain/install-video-tools.sh` to `re-team/toolchain/` (where re-video-editing runs it) and tells the client the check result in plain words.
- **Deal of the Week fallback.** If the email-campaign tool is missing, not connected or cannot create draft campaigns, the agent delivers the full email (subject, preview text, HTML, copyable body and images) for the client to paste. The skill now says how the mystery-graphic base image (built-in image generation, saved and reused; plain Pillow base otherwise) and the preview PNG (browser screenshot or headless browser) are made, and to install Pillow if missing.
- **Region-neutral deal wording** in re-deal-coordination, the Deals Coordinator spec, re-daily-briefing, the email-scan checklist, README and the Deal of the Week references (for example "conditions/contingencies", "purchase agreement (in Ontario: Agreement of Purchase and Sale)", "business days").
- Video wording: transcription runs locally with Whisper; no paid voice service is used. ghost-editor notes that no API key is needed for talking-head edits.
- README "What you need" notes Deal of the Week (MLS login plus email-campaign tool) and Video Editor (no paid accounts). manifest.yaml lists the email-campaign tool and the platform capabilities video tools (local), web search and browser access.
- ghost-editor is pinned to public commit 68584c7. Removed the unfinished "video-use: TO CONFIRM" line from the video toolchain script. Fixed a stale vendor_name note in the answers schema.

### Existing installs
- No new questions. Reinstall the changed skills listed in updates/1.2.2.md, copy the toolchain script if Video Editor is installed, and record 1.2.2.

## 1.2.1

### Fixed
- Filled the repository address (Siddksur/real-estate-agent-os) in INSTALL.md, UPDATE.md and the front-door files, and the licensor (Agent Growth Hub) in LICENSE.md. No changes for existing installs beyond recording the version.

## 1.2.0

### Added
- **Listing Coordinator** (8th agent). Listing research, property and MLS history, quick and full CMAs with pricing scenarios, hyperlocal street, building and neighbourhood intelligence, comparables, active-competition and stale-listing reviews, photo-based property assessment, seller reports and market updates, and learning from agent corrections and actual sale outcomes. Draft-only; the MLS is strictly read-only; it never invents numbers. Reports to the Chief of Staff; coordinates with the Deals Coordinator and the Marketing Manager. Created last (create_order 8).
- Skill **re-listing-intelligence** (generalized from the source team's listing skill): routing table, reference playbooks (MLS research, comparable selection, valuation, statistics, hyperlocal intelligence, monitoring, knowledge base, reporting, visual assessment), CMA and seller-report templates, record templates, seven market-neutral Python helper scripts and 25 offline tests. The scripts contain no MLS endpoints; they compute from JSON the agent has gathered and verified.
- Optional routine template **weekly-listing-scan**: off by default; created only when the owner asks the Chief of Staff.
- Interview: Card 15 (Listings and CMAs, 6 questions) and question 12.5 (MLS system); the helper choice is split into questions 5.2 and 5.3 so each stays at 6 options or fewer; the confirm card is now Card 16. Estimated time about 11 to 16 minutes.
- New profile fields: `mls_system_name`, `mls_board_name`, `service_areas`, `listing_property_types`, `cma_style`, `cma_audience`, `cma_pricing_format`; derived `market_city`, `currency_code`, `area_unit`, `listing_scan_cron` and the three peer-agent-id placeholders.
- **Update packs** (updates/1.1.0.md, updates/1.2.0.md) and a rewritten UPDATE.md that adds a new agent to an existing install: ask only the new cards, install only new or changed skills, create only the new agent (silent, same sidebar section), update the Chief of Staff roster and add a line to the affected agents (by edit, by message, or exact text for the client to paste), send the new agent its team ids, record the new version and run a read-only check. Existing agents and routines are never deleted, recreated or touched.

### Changed
- The Chief of Staff, Deals Coordinator and Marketing Manager specs and the re-cos-delegation skill know the Listing Coordinator (routing for listing and CMA requests; handoffs both ways).
- INSTALL.md Step 7 fills peer-id placeholders; Step 8 now also sends peer ids to the Deals Coordinator, Marketing Manager and Listing Coordinator (one confirming line each; no messages to the client).
- integrations/mls.md has a Listing Coordinator section (read-only research, photo viewing, licensing, sign-in codes only with the client's consent).
- Tests: verify-install row 8 and smoke-test item 10 cover the Listing Coordinator.

### Notes and limits
- MLS login always comes from the client's vault or the platform's sign-in tools. One-time codes are read from the client's email only if they set up forwarding and consented; otherwise the agent asks once.
- The skill is region-neutral: statistics publishers, planning, school, flood and condo-disclosure sources are discovered per region (marked "adapt to your board"). Helper scripts need Python 3.10+ and are unit-agnostic (field names say sqft; use one unit consistently).
- The platform may not allow editing an existing agent's instructions; the update flow then falls back to a message the agent saves to memory, or exact text for the client to paste.

## 1.1.0

### Changed
- **Repository access is checked first.** INSTALL.md now checks repository access in Step 1, right after starting the log and before the greeting and interview. If access fails, the install stops there before any question is asked. The greeting is now Step 2 and the interview Step 3; Steps 4 to 13 keep their numbers.
- **Questions first (hard rule).** The installing bot asks every interview question itself and creates no agents, installs no routines and messages no other agent until the interview is complete or the client explicitly skips the remaining questions. Written into INSTALL.md, the re-onboarding-interview skill and the front-door getting-started skill.
- **No welcome messages on creation.** Every agent spec (full and short instructions) tells the agent not to send a greeting or welcome message when created. Only the Chief of Staff sends one short hello, after the install finishes. New INSTALL Step 14 tells the client their team is ready and that the Chief of Staff is their one point of contact; the final report is now Step 15.
- **Interview as click-to-answer question cards.** onboarding/interview-script.md now uses the platform's question-card tool (SendQuestion): 15 cards of at most 8 questions, with checkboxes (multiSelect) and free-text (allowCustom) where useful, plus up to 7 short typed questions for names, brokerage, market and open questions. Numeric answers are ranges with a free-text box for an exact number. Skip uses the schema default. A plain-text fallback with numbered options covers platforms without question cards. Estimated time drops from 35 to 45 minutes to about 10 to 15 minutes.

### Added
- Optional profile fields: `years_in_business_exact`, `team_size`, `team_size_exact`, `deals_closed_range`, `deals_closed_exact`, `deals_active_range`, `deals_active_exact`, `posts_per_week_exact`, `dotw_price_cap_exact`. Existing v1.0.0 profiles stay valid; updates do not ask for these.

## 1.0.0 (first release)

### Added
- Seven agents: Chief of Staff, CRM Opportunities, Content & Social, Marketing Manager, Deals Coordinator, Deal of the Week, Video Editor.
- Thirteen new skills plus a pointer to the open-source ghost-editor skill.
- Manager pattern: the Chief of Staff keeps a roster of every sub-agent with its id and delegates routines and tasks through the re-cos-delegation skill. Sub-agents create routines on themselves and report back.
- 8-stage onboarding interview, one question at a time, with every answer mapped to a placeholder, memory fact, routine or connector.
- Client profile (memory plus a local YAML file) so updates refill placeholders without re-interviewing.
- Install report that only claims what was verified.

### Decisions settled from the source material
- **Deal of the Week sends from the client's CRM email tool** (for example HighLevel email campaigns), not Mailchimp. Mailchimp's custom-code editor could not be filled by automation, which forced a manual paste every week; the CRM path worked end to end.
- **Deal of the Week features one home per week.** The earlier format with two runners-up was dropped because a single pick made the reply auto-response simple and reliable.
- **No mailto buttons in the teaser.** A mailto button starts a new email thread, so reply-based automations and STOP handling never fire. Readers use the normal Reply button; the only button is "Talk to us" (booking link).
- **The reply-router subject filter is case-sensitive in HighLevel**, so every subject must contain a fixed phrase (default "Deal of the").
- **Resend to unopened is on** for every Deal of the Week campaign (12 or 24 hours).
- **The Chief of Staff knows every sub-agent.** The source setup listed only two of six specialists in the Chief of Staff's instructions; the roster is now written at install and updated whenever an agent is added.
- **The Chief of Staff has a briefing routine from day one.** The source setup had none.
- **MLS and CRM sign-in codes:** where the client allows it, codes are forwarded to the work inbox so the agent reads them itself instead of interrupting the client. Otherwise the agent asks once, clearly, and never triggers repeat codes.
- **Social publishing is new in v1** and drafts-only by default. It was not part of the source setup.
