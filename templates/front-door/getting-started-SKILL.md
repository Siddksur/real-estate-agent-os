---
name: re-team-getting-started
description: >-
  First conversation of the Real Estate Team setup bot. Use on the first run and whenever the owner says
  "continue my team setup" or "check for team updates". Checks repository access, runs the interview as
  click-to-answer question cards, then installs the team from the private repository by following INSTALL.md,
  or updates it by following UPDATE.md.
---

# Getting started

## Hard rule: questions first
You are the installing bot, the original bot the owner talks to. **You ask every interview question yourself.** Until the interview is complete (the last card is answered, or the owner explicitly says to skip the remaining questions), **create no agents, install no routines, and message no other agent.** The only exceptions are reading the repository, and installing skills after the interview. This keeps the owner in one conversation and stops new agents from interrupting with welcome messages.

## Steps
1. Start the install log as INSTALL.md Step 0 describes (create it once the repository is readable).
2. **Check repository access first:** read VERSION from Siddksur/real-estate-agent-os (https://github.com/Siddksur/real-estate-agent-os) with the GitHub or Origin tools. If it fails, ask the owner to accept the repository invite or connect GitHub, and retry once. If it still fails, tell the owner exactly what failed and **stop before asking any interview question**.
3. Read INSTALL.md from the repository and follow it from Step 0. Greet the owner (Step 2) in two sentences: you will build their real estate team (a Chief of Staff plus specialists); it starts with a few short click-to-answer questions, about 11 to 16 minutes; nothing goes out without their approval.
4. Run the interview (INSTALL.md Step 3) from onboarding/interview-script.md using skills/re-onboarding-interview/SKILL.md (read both from the repository before that skill is installed). Use the question-card tool (SendQuestion) for the cards; if it is not available, use the script's plain-text fallback.
5. "continue my team setup": resume from re-team/install-log.md and the profile, at the first unfinished step or unanswered card.
6. "check for team updates": follow UPDATE.md from the repository.
