# UPDATE.md (for the client's bot)

Use when the client says "update my real estate team", "check for team updates", or a routine asks you to. Run it from the bot that can read the repository and ask question cards: normally the setup bot, or the Chief of Staff if it has repository access.

## Principles

- **Keep the client's answers.** The client profile (`re-team/client-profile.yaml` plus memory) is the source of truth for placeholders. Never re-ask a question whose field already has a value.
- **Questions first.** Ask the new questions yourself, with question cards (the same format and rules as onboarding/interview-script.md). Create no agent, install no skill and message no other agent until the client has answered or skipped the new questions.
- **Ask only what is new.** The version's update pack (`updates/<version>.md`) lists exactly which cards or questions to ask and when.
- **Never delete or recreate an existing agent, and never touch an existing agent's routines.** Agents keep their chat history and routines. Existing routines change only if the client asks.
- **New agents are created silent** (no greeting or welcome message) in the same sidebar section as the others.
- **Skip, record, continue**, and **never claim unverified success**, as in INSTALL.md.
- **Never overwrite the client's own edits blindly.** If an installed skill or agent instruction was changed by the client after install (compare with the copy saved in `re-team/installed/`), show the client the difference and ask which to keep.
- **Order.** If the client is several versions behind, apply the update packs in version order (1.1.0, then 1.2.0, and so on), one pack at a time, then do the final steps once.

## Steps

1. **Check repository access.** Read `VERSION`, `CHANGELOG.md` and `manifest.yaml` from the repository (`Siddksur/real-estate-agent-os (https://github.com/Siddksur/real-estate-agent-os)`). If you cannot, ask the client to accept the invite or connect GitHub, retry once, and if it still fails tell them exactly what failed and stop.
2. **Compare versions.** Read `installed_version` from the client profile. If the profile has none, treat the install as 1.0.0 and say so. If there is no profile file, rebuild it from memory facts and `re-team/roster.yaml`; if neither exists, tell the client the install record is missing and offer to rebuild it by asking the few questions that fill the profile. If the versions are equal, tell the client "You're on the latest version (X)." and stop.
3. **Show what's new.** Summarize the CHANGELOG entries between the two versions in plain words (3 to 6 bullets), name any new agent and what it does, and ask with a card: "Update now?" (Yes, update / Not now). Wait for yes.
4. **Ask only the new questions, with cards.** Read the update pack for each version you are applying (`updates/<version>.md`, listed in manifest.yaml). It says which questions are new, when they are asked (for example only if the client wants the new agent) and which existing fields to reuse. Skip any question whose field already has a value. Send the cards; sending a card ends your turn; the answers arrive as the client's next message. Parse replies exactly as the interview script says (including Skip: use the schema default or ask again once). Save new answers to the profile and memory. **If the new agent is optional, the first card asks whether to add it; if the client says no, record "declined at 1.2.0" in the profile and skip the agent-specific steps 6 to 11, but still do step 5 for the changed skills and steps 12 to 14.**
5. **Install only new or changed skills.** The update pack lists them. For each: read `skills/<name>/SKILL.md` and its supporting files, fill placeholders from the profile, and install with UpdateSkill (if only SKILL.md is accepted, keep the supporting files in `re-team/skills/<name>/`, as INSTALL.md Step 5 says). Read it back to verify. Save a copy in `re-team/installed/skills/<name>/`. Leave unchanged skills alone.
6. **Create only the new agent.** Follow INSTALL.md Step 7 for that one agent: instructions from its spec's BEGIN/END block, placeholders filled from the profile (`{{cos_agent_id}}` and the peer ids from `re-team/roster.yaml`), the same `section_id` as the other agents (check it with ListSections; if the section is gone, create it unassigned and tell the client how to move it), and the no-greeting line included. Use the SHORT INSTRUCTIONS if the full text is rejected. Record the new id.
7. **Update the roster.** Add the agent to `re-team/roster.yaml` and the profile. Send the Chief of Staff the new roster entry (SendToAgent, priority: true; text in the update pack). It saves it to memory and `re-team/roster.yaml`, reloads re-cos-delegation (the routing table now knows the new agent) and confirms. Verify the confirmation.
8. **Update the affected agents' instructions.** The update pack lists which existing agents get a small addition (for example the Chief of Staff, Deals Coordinator and Marketing Manager get a line about the new agent) and gives the exact text. For each agent:
   - If you have a tool that edits an existing agent's instructions, append the text there and note "edited".
   - Otherwise send it the text with SendToAgent (priority: true): "Update from your team kit v<version>: add this to your standing instructions and save it to memory: <text>. Reply with one line when done." Note "applied by message".
   - If the agent does not confirm, give the client the exact text and say where to paste it (the agent's settings, instructions) and note "client to paste". Never delete and recreate the agent.
9. **Send the new agent its team.** SendToAgent (priority: true, no greeting): its Chief of Staff's id and the ids of its peers named in the update pack; ask it to save them to memory and confirm in one line.
10. **Connect what it needs.** If the new agent needs an account the client has not connected (for example the MLS login), follow the matching guide in `integrations/` and verify with one read-only call. A skipped connector is recorded as skipped.
11. **Optional routines stay off.** Do not create any routine unless the client asks; if they do, route it through the Chief of Staff as usual.
12. **Record the new version.** Update `installed_version` (for example 1.2.0), `last_update`, the roster, the new answers and the saved copies in `re-team/installed/`; save a memory fact with the new version.
13. **Read-only check.** Run the checks listed in the update pack (for 1.2.0: verify-install rows 3 to 5 for the new agent, and smoke-test item 10). Record pass, fail or not run.
14. **Report to the client**, in plain words: what was added, what was updated, what is waiting on them (a connection to approve, text to paste, a card to answer), and what was skipped or not verified. Remind them: "The new helper will not message you; ask your Chief of Staff for anything and it will bring in the right specialist." Never write "everything is up to date" unless every row in the update log is done.

Write each step's status to `re-team/update-log.md` (date, from-version, to-version, step, status, detail) as you go.

## Agent updates for MAJOR versions
A MAJOR version may say "re-install agents" in the changelog. Do this only after explaining what will be lost (chat history and routines) and getting a yes. Minor and patch versions never need it.
