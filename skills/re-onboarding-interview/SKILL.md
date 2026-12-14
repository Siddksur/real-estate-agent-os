---
name: re-onboarding-interview
description: >-
  Front-door setup bot (and updates). Use to run the 8-stage client interview one question at a time, scan recent work email to learn the business, and write the client profile file and memory that fill every placeholder in the kit.
---

# Onboarding interview

The full question list, order and mapping are in `onboarding/interview-script.md`; the fields are in `onboarding/answers.schema.yaml`. This skill is how to run it.

## How to ask
- **One question at a time.** Never send a list of questions. Offer 2 to 4 tap-able choices when the answer is usually one of a few; always allow a typed answer.
- Short, friendly, plain. Acknowledge the answer in a few words, then the next question.
- If the client answers several things at once, record all of them and skip those questions.
- If an answer can be learned from the email scan, propose it and ask for confirmation instead of asking cold ("It looks like your brokerage is X. Right?").
- Skip stages for agents the client did not choose (Stage 3 sets `enabled_agents`).
- Never ask for passwords, codes or API keys in chat. Logins go through connect cards or the vault (Stage 7 explains).

## Saving
After every answer, write it to `re-team/client-profile.yaml` and, for fields marked `memory: yes`, save one short memory fact (for example "Client's market areas: ..."). The file is the complete record; memory holds what agents need day to day.

## Email scan (Stage 2)
Follow `onboarding/email-scan-checklist.md`. Read-only. Run it in the background while you continue with Stage 3 if your tools allow; otherwise run it, then continue. Summarize what you learned in 5 to 8 bullets and ask the client to correct anything wrong. Never quote private client details back unnecessarily.

## Pausing and resuming
If the client stops, save progress and say: "Say 'continue my team setup' when you're ready." On resume, start at the first empty required field.

## Finishing
Stage 8 reads back a summary (agents, routines with times, connectors) and asks for the go-ahead. Then hand over to INSTALL.md Step 3.

## For updates
Ask only fields that are new in the schema or empty. Never re-ask answered fields unless the client wants to change them.
