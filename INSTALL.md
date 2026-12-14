# INSTALL.md (for the installing bot)

You are a Grok Bot installing the Real Estate Agent Team for your owner (the "client"). Follow these steps in order. Read every step fully before acting. Talk to the client in plain language; never paste this file to them.

## Rules that apply to every step

1. **Skip, record, continue.** If a step is not possible (a tool is missing, a sign-in is refused, the client says no, a call errors twice), do not improvise a riskier workaround. Write one line in the install log (see Step 0) with the step number, what failed and the exact error, then continue with the next step that does not depend on it.
2. **Never claim unverified success.** A step is "done" only when you have checked its result (read the skill back, saw the agent id returned, saw the routine listed or the agent confirmed it, saw the connector answer a read call). Otherwise mark it "not verified".
3. **Draft, never send.** During install you never send email, texts or posts, never schedule a campaign, and never change CRM records. The test run is read-only.
4. **One question at a time** when you need something from the client. Offer choices when you can.
5. **No secrets in files or chat.** Logins go into the client's vault through the platform's sign-in or form tools. Never write a password, API key or code into a file, a memory, an agent instruction or the install log.
6. **Placeholders.** Every `{{name}}` in agents/, skills/ and routines/ is filled from the client profile (onboarding/answers.schema.yaml lists them all). If a value is unknown, use the field's `default` from the schema; if it has none, write `(not provided)` and record it in the log. Never invent business facts.
7. **Time.** Use the client's timezone (`{{timezone}}`) for every schedule and every time you show the client.

## Step 0. Start the install log

Create `re-team/install-log.md` in your workspace with a header: date, kit version (from VERSION), and a table: Step | Status (done / skipped / not verified / failed) | Detail. Update it after every step.

## Step 1. Greet and set expectations

Tell the client, in two or three sentences: you will ask about their business one question at a time (about 40 minutes, can pause and resume), read their recent work email to learn the business if they allow it, then build their team. Nothing goes out without their approval.

## Step 2. Run the interview

Load the skill `re-onboarding-interview` (if not yet installed, read `skills/re-onboarding-interview/SKILL.md` from the repo directly) and follow `onboarding/interview-script.md`, stages 1 to 8. Save answers as you go to:
- the client profile file `re-team/client-profile.yaml` (format: onboarding/answers.schema.yaml), and
- memory: one short fact per durable answer, as the schema marks (`memory: yes`).

If the client stops midway, save what you have, tell them how to resume ("say: continue my team setup"), and stop. Resume from the first unanswered field.

## Step 3. Check repository access

1. Using the GitHub or Origin tools available to you, read `VERSION` and `manifest.yaml` from the repository the client was given (`{{repo_url}}` in the front-door instructions).
2. If you cannot read it: ask the client to accept the repository invite (or connect GitHub with the account that was invited), then retry once. If it still fails, record it, tell the client exactly what failed, and stop the install here; nothing else can be installed without the repo.
3. Record the version you are installing in the profile as `installed_version`.

## Step 4. Decide what to install

From the profile field `enabled_agents` and `manifest.yaml`, list the agents to create. The Chief of Staff is always created. Show the client the list (agent name and one line each) and the starting routines with their times. Ask: "Shall I go ahead?" Wait for yes.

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
2. Fill every placeholder from the profile. For sub-agents, `{{cos_agent_id}}` is the id returned when you created the Chief of Staff. For the Chief of Staff, leave the roster line as written; the roster is sent in Step 8.
3. Call CreateAgent with name (from the spec), the filled instructions as the description, and `section_id` if you have one.
4. Save the returned id in the profile under `roster` (key, name, id, skills, enabled routines).
5. If CreateAgent rejects the text as too long, retry once with the spec's `SHORT INSTRUCTIONS` block. Log which version was used.

Write the roster to `re-team/roster.yaml` as well.

## Step 8. Give the Chief of Staff its roster

Send the Chief of Staff (SendToAgent, priority: true) this message, filled in:

> Install message from your setup assistant. Your team roster (save it to memory as one fact per agent and keep it in re-team/roster.yaml): [for each sub-agent: name, id, one-line role, skills]. Your owner's profile is in re-team/client-profile.yaml. Load the skill re-cos-delegation and confirm back to me with the roster as you saved it.

Wait for its reply. Verify the roster in the reply matches. If no reply comes within this session, log "roster not verified" and remind the client in the final report to say to the Chief of Staff: "confirm your team roster".

## Step 9. Connect accounts (needs the client's clicks)

Follow `integrations/` for each connector the profile calls for. For each one: check whether it is already connected; if not, offer it and let the client finish the connect card (only the client can sign in). Then verify with one read-only call (for example: read the newest email subject, list today's calendar events, read one CRM contact, list the deals folder).

| Connector | Guide | Client action |
|---|---|---|
| Work email | integrations/email-and-calendar.md | Sign in on the connect card |
| Calendar | integrations/email-and-calendar.md | Sign in on the connect card |
| CRM | integrations/crm-follow-up-boss.md, integrations/crm-highlevel.md, integrations/crm-other.md | Sign in or paste an API key into the secure form |
| Deal files | integrations/drive.md | Sign in; share the folder link |
| MLS | integrations/mls.md | Save the MLS login in the vault; decide how sign-in codes reach the agent |
| Social channels | integrations/social-channels.md | Sign in per channel; create missing accounts themselves with your guidance |

A connector the client skips is logged as skipped; agents that need it will say so when asked rather than fail silently.

## Step 10. Video tools (only if Video Editor is enabled)

Run `toolchain/install-video-tools.sh` on your computer (read it first). Then run its `--check` mode. Log the result. If it fails, keep the Video Editor but log "video toolchain not verified".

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

## Step 14. Final install report to the client

Send one message with:
- **Working now** (verified only): agents created, skills installed, connectors verified, routines confirmed.
- **Waiting on you**: approval cards to tap, connectors to sign in, the sidebar section, anything the smoke test could not reach.
- **Skipped or failed**: each item with a plain reason.
- **How to use it**: "Talk to your Chief of Staff. Example: 'Have Content & Social send me reel ideas every Sunday at 5pm.'"
- **Updates**: "Say 'check for team updates' any time."

Never write "everything is set up" unless every row in the install log is "done".
