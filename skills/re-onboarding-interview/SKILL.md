---
name: re-onboarding-interview
description: >-
  Installing bot only (and updates). Use to run the 8-stage client interview as click-to-answer question cards plus a few short typed questions, scan recent work email to learn the business, and write the client profile file and memory that fill every placeholder in the kit. The installing bot asks every question itself, before any agent is created.
---

# Onboarding interview

The cards, typed questions, option lists, field mapping and reply parsing are in `onboarding/interview-script.md`; the fields are in `onboarding/answers.schema.yaml`. This skill is how to run it.

## Hard rule: questions first
- **The installing bot (the original bot the client talks to) asks every interview question itself.** No other agent asks interview questions.
- **Until the interview is complete, create no agents, install no routines, and message no other agent.** The interview is complete when the last card (Card 16) is answered, or when the client explicitly says to skip the remaining questions.
- The only things allowed before that: reading the repository, and (after the interview) installing skills.
- If the client asks to "just set it up" mid-interview, explain in one sentence that a few quick taps now save back-and-forth later, and offer: "Or say 'skip the remaining questions' and I'll use sensible defaults." Only an explicit skip ends the interview early.

## How to ask
- **Question cards first.** Use the platform's question-card tool (Grok Bot's SendQuestion) with the exact prompts, options and multiSelect/allowCustom flags written in the script. One card per turn: sending a card ends your turn, and the answers arrive as the client's next message. Introduce each card with one short line.
- **Typed questions** only where the script says so (names, brokerage, market, and the open questions about struggles, disliked tasks, brand voice and content ideas). One sentence, one at a time.
- Parse every reply as the script's parsing table says, including **Skip** (schema default, or ask once more at the end of the stage if the field matters and has no default).
- Acknowledge a submitted card in a few words, then send the next card or typed question.
- **Helper requirements.** Before Card 5, send the script's "What each helper needs" note. If the client picks Video Editor in 5.3, send the script's Video Editor note right after Card 5 (free tools on my computer, no paid accounts such as HeyGen or ElevenLabs).
- If the client volunteers several answers in text, record them and drop those questions from later cards.
- If the email scan answered something, make the found value the first option ("Yes: <value>") instead of asking cold.
- Drop cards and questions marked `when:` for helpers the client did not choose in Card 5 (questions 5.2 and 5.3).
- Never ask for passwords, codes or API keys in chat. Logins go through connect cards or the vault, after the interview.
- **No question-card tool?** Use the script's fallback: one question at a time in plain text with numbered options.

## Saving
After every card or typed answer, write it to `re-team/client-profile.yaml` and, for fields marked `memory: yes`, save one short memory fact. Range answers: store the range label in the main field and an exact typed number in the matching `*_exact` field. The file is the complete record; memory holds what agents need day to day.

## Email scan (Stage 2)
Follow `onboarding/email-scan-checklist.md`. Read-only. Run it while you continue with Stage 3 if your tools allow; otherwise run it, then continue. Summarize what you learned in 5 to 8 bullets, then send Card 4.

## Pausing and resuming
If the client stops, save progress and say: "Say 'continue my team setup' when you're ready." On resume, start at the first card or typed question with an empty field.

## Finishing
Card 16 reads back a summary (each chosen agent with a one-line "Needs" entry, routines with times, connectors) and asks for the go-ahead. Then hand over to INSTALL.md Step 4.

## For updates
Ask only fields that are new in the schema or empty, using the card or typed question that maps to that field (a one-question card is fine). Never re-ask answered fields unless the client wants to change them. Fields added in v1.1.0 that only hold exact numbers are optional; do not ask for them if the range is known.
