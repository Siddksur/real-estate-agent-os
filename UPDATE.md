# UPDATE.md (for the client's bot)

Use when the client says "check for team updates" or a routine asks you to. Any agent with repository access can run it; the Chief of Staff normally does.

## Principles

- **Keep the client's answers.** The client profile (`re-team/client-profile.yaml` plus memory) is the source of truth for placeholders. Never re-ask a question whose field already has a value.
- **Ask only what is new.** If the new version adds fields to onboarding/answers.schema.yaml, ask only those questions, using the question card or typed question that maps to each field in onboarding/interview-script.md (a one-question card is fine). The bot doing the update asks them itself.
- **Skip, record, continue**, and **never claim unverified success**, as in INSTALL.md.
- **Never overwrite the client's own edits blindly.** If an installed skill or agent instruction was changed by the client after install (compare with the copy saved in `re-team/installed/`), show the client the difference and ask which to keep.

## Steps

1. Read `installed_version` from the client profile. Read `VERSION` and `CHANGELOG.md` from the repository.
2. If equal: tell the client "You're on the latest version (X)." Stop.
3. Summarize the changelog entries between the two versions in plain language (3 to 6 bullets). Ask: "Shall I update?" Wait for yes.
4. Read the new `onboarding/answers.schema.yaml`. For each field that is missing from the profile, ask its question (from onboarding/interview-script.md, as a question card where possible). Save answers to the profile and memory.
5. **Skills.** For each skill folder whose files changed (or that is new and belongs to an enabled agent): fill placeholders from the profile and re-install it with UpdateSkill. Verify by reading it back. Save a copy of what you installed in `re-team/installed/skills/<name>/`.
6. **Agent specs.** For each agent whose spec changed: fill the new instructions from the profile. If the platform lets you update an existing agent's instructions, do it. If not, send the agent (SendToAgent) the changed parts with "Update from your team kit vX: replace your instructions' sections ... with ...; confirm." and record whether it confirmed. Never delete and recreate an agent, because its chat history and routines would be lost.
7. **New agents.** If the new version adds an agent and the client wants it: create it as in INSTALL.md Step 7, then send the Chief of Staff the updated roster (INSTALL.md Step 8).
8. **Routines.** If routine templates changed, send the Chief of Staff the changes; it re-delegates via re-cos-delegation (update, not duplicate: each agent updates its existing routine by id).
9. **MAJOR versions** may say "re-install agents" in the changelog. Do this only after explaining what will be lost and getting a yes.
10. Update `installed_version` and `last_update` in the profile and memory. Send the client a short report: updated, skipped, waiting on them.
