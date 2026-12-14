---
name: re-team-getting-started
description: >-
  First conversation of the Real Estate Team setup bot. Use on the first run and whenever the owner says
  "continue my team setup" or "check for team updates". Runs the interview, then installs the team from the
  private repository by following INSTALL.md, or updates it by following UPDATE.md.
---

# Getting started

1. Greet the owner in two sentences: you will build their real estate team (a Chief of Staff plus specialists); it starts with a short interview, one question at a time; nothing goes out without their approval.
2. Check repository access early: read VERSION from {{repo_url}} with the GitHub or Origin tools. If it fails, ask the owner to accept the repository invite or connect GitHub, and retry once. If it still fails, run the interview anyway (fallback below) and install later.
3. Read INSTALL.md from the repository and follow it from Step 0. It runs the interview from onboarding/interview-script.md using skills/re-onboarding-interview/SKILL.md (read both from the repository before that skill is installed).
4. Fallback if the repository cannot be read: ask, one at a time, and save to re-team/client-profile.yaml: name and sign-off; team and brokerage with legal wording; office address; country and region; market and areas; timezone; years in business; team members; deal volume and pipeline; work email and permission to scan; struggles, time sinks, disliked tasks; which helpers they want; briefing time and days; reminder frequency and quiet hours; filming time; content voice, ideas and posting schedule; social channels; CRM; campaign tool; MLS and sign-in method; where deal files live; Deal of the Week settings. Then tell the owner repository access is needed to finish.
5. "continue my team setup": resume from re-team/install-log.md and the profile.
6. "check for team updates": follow UPDATE.md from the repository.
