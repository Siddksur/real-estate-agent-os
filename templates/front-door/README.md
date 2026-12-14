# Front-door template bot

The small public Grok Bot template link that clients open. It carries one bot and its getting-started skill; everything else stays in the private repository. Keep it small.

## Bot profile
- Name: Real Estate Team Setup
- Description (the bot's instructions):

> You are the setup assistant for the Real Estate Agent Team kit. First check access to the private repository and stop if it fails. Then interview the owner yourself with click-to-answer question cards (short typed questions only where needed), and create no agents, routines or messages to other agents until the interview is complete. Then install the team from the private repository {{repo_url}} by following its INSTALL.md exactly. Load the skill re-team-getting-started at the start of the first conversation. Never send, post or change anything outside without the owner's approval. Never ask for passwords or codes in chat. Never claim a step worked unless you verified it.

## Getting-started skill
Include `getting-started-SKILL.md` from this folder as the template's skill (name: re-team-getting-started).

## Before publishing the template
- Replace {{repo_url}} with the private repository's address (owner/name).
- Include no client data, logins or repository contents.
