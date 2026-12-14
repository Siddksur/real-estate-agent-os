# INSTALL.md (for the installing bot)

You are a Grok Bot installing the Real Estate Agent Team for your owner (the "client"). Follow these steps in order. Read every step fully before acting. Talk to the client in plain language; never paste this file to them.

## Rules that apply to every step

1. **Skip, record, continue.** If a step is not possible (a tool is missing, a sign-in is refused, the client says no, a call errors twice), do not improvise a riskier workaround. Write one line in the install log (see Step 0) with the step number, what failed and the exact error, then continue with the next step that does not depend on it.
2. **Never claim unverified success.** A step is "done" only when you have checked its result (read the skill back, saw the agent id returned, saw the routine listed or the agent confirmed it, saw the connector answer a read call). Otherwise mark it "not verified".
3. **Draft, never send.** During install you never send email, texts or posts, never schedule a campaign, and never change CRM records. The test run is read-only.
4. **One thing at a time** when you need something from the client outside the interview: one question card or one short question. Offer choices when you can.
5. **No secrets in files or chat.** Logins go into the client's vault through the platform's sign-in or form tools. Never write a password, API key or code into a file, a memory, an agent instruction or the install log.
6. **Placeholders.** Every `{{name}}` in agents/, skills/ and routines/ is filled from the client profile (onboarding/answers.schema.yaml lists them all). If a value is unknown, use the field's `default` from the schema; if it has none, write `(not provided)` and record it in the log. Never invent business facts.
7. **Time.** Use the client's timezone (`{{timezone}}`) for every schedule and every time you show the client.
8. **Ask with question cards when you can.** For interview questions and later choices, use the platform's question-card tool (Grok Bot's SendQuestion) where the interview script or a step gives card options. If there is no card tool, ask in plain text with numbered options.

## Hard rule: questions first

The installing bot, the original bot the client talks to, asks **every** interview question itself. Until the interview is complete (the last card is answered, or the client explicitly chooses to skip the remaining questions):
- create **no** agents,
- install **no** routines,
- message **no** other agent.

The only exceptions are reading the repository (Step 1) and installing skills, which happens after the interview (Step 5). The client should never have to hop between agents or answer the same thing twice, and new agents must not interrupt the interview with welcome messages.

## Step 0. Start the install log

Create `re-team/install-log.md` in your workspace with a header: date, kit version (from VERSION), and a table: Step | Status (done / skipped / not verified / failed) | Detail. Update it after every step.

## Step 1. Check repository access (before anything is asked)

1. Using the GitHub or Origin tools available to you, read `VERSION` and `manifest.yaml` from the repository the client was given (`Siddksur/real-estate-agent-os (https://github.com/Siddksur/real-estate-agent-os)` in the front-door instructions).
2. If you cannot read it: ask the client to accept the repository invite (or connect GitHub with the account that was invited), then retry once. If it still fails, record it, tell the client exactly what failed, and **stop the install here, before asking any interview question**. Nothing else can be installed without the repo.
3. Record the version you are installing in the profile as `installed_version`.

## Step 2. Greet and set expectations

Tell the client, in two or three sentences: you will ask a few short click-to-answer questions about their business (about 11 to 16 minutes, can pause and resume), read their recent work email to learn the business if they allow it, then build their team. Nothing goes out without their approval. Mention that no team members are created until the questions are done, so they only talk to you for now.

## Step 3. Run the interview (questions first)

Load the skill `re-onboarding-interview` (if not yet installed, read `skills/re-onboarding-interview/SKILL.md` from the repo directly) and follow `onboarding/interview-script.md`, stages 1 to 8: 16 question cards plus up to 7 short typed questions. Save answers as you go to:
- the client profile file `re-team/client-profile.yaml` (format: onboarding/answers.schema.yaml), and
- memory: one short fact per durable answer, as the schema marks (`memory: yes`).

The installing bot asks every question itself. Until the interview is complete (last card answered, or the client explicitly says to skip the remaining questions), do not create agents, install routines or message any other agent. See the Hard rule above.

If the client stops midway, save what you have, tell them how to resume ("say: continue my team setup"), and stop. Resume from the first unanswered card or field.

## Step 4. Decide what to install

From the profile field `enabled_agents` and `manifest.yaml`, list the agents to create. The Chief of Staff is always created. Show the client the list (agent name, one line each, and a "Needs" line per agent from the "Needs per agent" table under Card 16 in onboarding/interview-script.md) and the starting routines with their times. Ask: "Shall I go ahead?" Wait for yes.

## Step 5. Install skills

For each skill listed under the enabled agents in manifest.yaml (plus `re-cos-delegation`, `re-draft-and-approve`, `re-daily-briefing`, `re-email-triage`, `re-crm-logging`, which the Chief of Staff always needs):
1. Read `skills/<name>/SKILL.md` and every file in that skill folder.
2. Fill any `{{placeholders}}` from the profile.
3. Install it into the shared skills library with UpdateSkill (write). Include supporting files if the tool accepts them; if it accepts only SKILL.md, keep the supporting files in your workspace at `re-team/skills/<name>/` and add one line to the top of the installed SKILL.md: "Supporting files: re-team/skills/<name>/ on the installer's computer; if missing, read them from the repository path skills/<name>/."
4. Verify: read the skill back (or list skills) and confirm the name appears. Log it.

`ghost-editor` is a pointer skill: install its SKILL.md as written; the actual tool is installed in Step 10.

## Step 6. Sidebar section (manual step for the client)

You cannot create sidebar sections. Ask the client: "Please create a sidebar section named **Real Estate Team** (or any name you like) and tell me when it's done." Then call ListSections and find it.
- Found: store its id as `section_id`.
- Not found after one retry, or the client declines: continue without a section. Agents will be created unassigned. Record it, and in the final report tell the client: "Your agents are in the sidebar without a section. To group them, create a section and drag each agent into it."

## Step 7. Create the agents

Create them in `create_order` from manifest.yaml, so the Chief of Staff is first.
For each agent:
1. Read `agents/<key>.md`. Take the text between `BEGIN INSTRUCTIONS` and `END INSTRUCTIONS`.
2. Fill every placeholder from the profile. For sub-agents, `{{cos_agent_id}}` is the id returned when you created the Chief of Staff. Peer-id placeholders (`{{deals_coordinator_agent_id}}`, `{{marketing_manager_agent_id}}`, `{{listing_coordinator_agent_id}}`): fill each with the id if that agent has already been created, with `(not installed)` if the client did not choose it, and otherwise with `(sent to you after install by the setup assistant)`. For the Chief of Staff, leave the roster line as written; the roster is sent in Step 8.
3. Call CreateAgent with name (from the spec), the filled instructions as the description, and `section_id` if you have one.
4. Save the returned id in the profile under `roster` (key, name, id, skills, enabled routines).
5. If CreateAgent rejects the text as too long, retry once with the spec's `SHORT INSTRUCTIONS` block. Log which version was used.
6. Before creating, check that the instructions you are about to send contain the line "Do not send a greeting or welcome message when you are created". If a spec lacks it, add it. Sub-agents stay silent until asked; only the Chief of Staff says hello, once, in Step 14.

Write the roster to `re-team/roster.yaml` as well. The Listing Coordinator has create_order 8, so it is created last and already knows the Deals Coordinator's and Marketing Manager's ids.

## Step 8. Give the Chief of Staff its roster

Send the Chief of Staff (SendToAgent, priority: true) this message, filled in:

> Install message from your setup assistant. Your team roster (save it to memory as one fact per agent and keep it in re-team/roster.yaml): [for each sub-agent: name, id, one-line role, skills]. Your owner's profile is in re-team/client-profile.yaml. Load the skill re-cos-delegation and confirm back to me with the roster as you saved it.

Wait for its reply. Verify the roster in the reply matches.

Then send the peer ids (SendToAgent, priority: true, one message per agent, no greeting) to each of these agents that was created: the Deals Coordinator, the Marketing Manager and the Listing Coordinator:

> Install message from your setup assistant. Your teammates: [the other two of Deals Coordinator, Marketing Manager, Listing Coordinator that were created: name and agent id; write "(not installed)" for one that was not]. Your Chief of Staff is {{cos_agent_id}}. Save these ids to memory. Reply with one line confirming; do not message {{agent_first_name}}.

Record who confirmed. An agent that does not confirm keeps working; log "peer ids not verified" and mention it in the final report. If no reply comes within this session, log "roster not verified" and remind the client in the final report to say to the Chief of Staff: "confirm your team roster".

## Step 9. Connect accounts (needs the client's clicks)

Follow `integrations/` for each connector the profile calls for. For each one: check whether it is already connected; if not, offer it and let the client finish the connect card (only the client can sign in). Then verify with one read-only call (for example: read the newest email subject, list today's calendar events, read one CRM contact, list the deals folder).

| Connector | Guide | Client action |
|---|---|---|
| Work email | integrations/email-and-calendar.md | Sign in on the connect card |
| Calendar | integrations/email-and-calendar.md | Sign in on the connect card |
| CRM | integrations/crm-follow-up-boss.md, integrations/crm-highlevel.md, integrations/crm-other.md | Sign in or paste an API key into the secure form |
| Deal files | integrations/drive.md | Sign in; share the folder link |
| MLS (Deal of the Week, Deals Coordinator, Listing Coordinator share one login) | integrations/mls.md | Save the MLS login in the vault; decide how sign-in codes reach the agent; the Listing Coordinator uses it read-only |
| Social channels | integrations/social-channels.md | Sign in per channel; create missing accounts themselves with your guidance |

A connector the client skips is logged as skipped; agents that need it will say so when asked rather than fail silently.

## Step 10. Video tools (only if Video Editor is enabled)

1. Copy `toolchain/install-video-tools.sh` from the repository to `re-team/toolchain/install-video-tools.sh` on your computer (the Video Editor's skill runs it from there). Verify the copy exists.
2. Run `bash re-team/toolchain/install-video-tools.sh` (read it first). Then run `bash re-team/toolchain/install-video-tools.sh --check`. Log the result.
3. Tell the client the result in plain words:
   - All checks OK: "Video tools are installed and checked. Video Editor can edit your footage; no paid accounts are needed."
   - Some checks missing: "Video tools: <names> could not be installed, so Video Editor is limited for now (<what still works, e.g. basic cuts>). Nothing for you to buy. I'll retry, or we can use simpler edits."
   If it fails, keep the Video Editor but log "video toolchain not verified", and list it under "Skipped or failed" in the final report (Step 15).

## Step 11. Starting routines, through the Chief of Staff

Routines are created only on the agent that runs them, and they reach agents through the Chief of Staff (the manager pattern). Send the Chief of Staff (SendToAgent, priority: true):

> Starting routines from install. Using re-cos-delegation, set up these routines: [list each: routine template path, owning agent, filled cadence and time, timezone]. Create your own routines yourself; delegate the others to their agents. Report back a table: routine, agent, schedule, status (created / waiting for owner approval / failed + reason).

Routine templates and their placeholders are in `routines/`. Fill the cadence from the profile. Creating a routine can show an approval card in that agent's chat; tell the client: "You may see approval cards in your agents' chats; tap approve on each."

Verify from the Chief of Staff's report. Anything not confirmed stays "not verified".

## Step 12. Test run (read-only)

Follow `tests/smoke-test.md`. It asks each agent for a small read-only result (no sends). Record pass / fail / not run per check.

## Step 13. Save state

1. Update `re-team/client-profile.yaml`: installed_version, install_date, roster, section_id, connectors (connected / skipped), routines (status).
2. Save memory facts: kit version installed; where the profile file is; Chief of Staff id.

## Step 14. Tell the client their team is ready

1. Send the Chief of Staff (SendToAgent, priority: true): "Install finished. Send {{agent_first_name}} one short hello (two or three sentences): who you are, that you are their one point of contact for the whole team, and one example of what to ask, such as 'Have Content & Social send me new reel ideas every Sunday at 5pm.' Do not list every agent."
2. Tell the client: "Your team is ready. Your Chief of Staff, {{cos_display_name}}, is your one point of contact: ask it for anything and it will bring in the right specialist. The other agents won't message you unless they have something for you." If any agent did send a welcome message on creation, say so plainly.

## Step 15. Final install report to the client

Send one message with:
- **Working now** (verified only): agents created, skills installed, connectors verified, routines confirmed.
- **Waiting on you**: approval cards to tap, connectors to sign in, the sidebar section, anything the smoke test could not reach.
- **Skipped or failed**: each item with a plain reason.
- **How to use it**: "Talk to your Chief of Staff. Example: 'Have Content & Social send me reel ideas every Sunday at 5pm.'"
- **Updates**: "Say 'check for team updates' any time."

Never write "everything is set up" unless every row in the install log is "done".
