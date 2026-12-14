# Changelog

All notable changes. Versions follow semantic versioning: MAJOR (breaking, re-install agents), MINOR (new skills or fields, may ask new interview questions), PATCH (fixes and wording).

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
