# Campaign setup in the CRM email tool

Default tool: the CRM's built-in email campaigns ({{campaign_platform}}). The steps below are written for HighLevel, the tool this workflow was proven on; the same pieces exist in most CRMs (see "Other tools").

## One-time setup (with the owner; some parts are UI-only)
1. **Sending address and domain**: use the CRM's verified sending domain (often a subdomain such as mail.yourdomain). Decide reply-to: the owner's work inbox or the CRM's tracked inbox. Replies must thread back into the CRM for the router to work; test with a non-user contact.
2. **Tags**: dotw-sent, dotw-replied-interest, dotw-question, dotw-identity-question, dotw-not-interested, dotw-book-a-call-clicked, dotw-details-sent. Reuse existing unsubscribed and do-not-contact tags.
3. **Custom values** (location level): dotw_week_label (set to the actual send date each week), dotw_hero_descriptor, dotw_hero_price.
4. **Trigger links** (tracked redirects): "DOTW - Hero listing" (redirect updated weekly to the listing's public or shareable link) and "DOTW - Book a call" (to {{booking_link}}).
5. **Email template folder** "Deal of the Week" with the standing **details auto-reply** template (templates/details-auto-reply.html): short, personal, hero only, "View the listing" via the hero trigger link, book-a-call button, brokerage footer, unsubscribe link.
6. **Reply router workflow** (built in the workflow builder; the API usually cannot create workflows, so guide the owner or use browser help with their approval):
   - Trigger: inbound email reply, subject contains "{{dotw_subject_phrase}}" (case-sensitive in HighLevel), contact does not have the realtor or agent tag.
   - Allow re-entry ON.
   - Branches (fail closed): STOP or unsubscribe words, then silence, mark email do-not-disturb, tag not-interested; "who is this", then tag identity-question, notify owner with contact name, email and a link to the conversation, create a task; interest or question words (yes, send, details, ?), then if not tagged dotw-details-sent: send details auto-reply, tag; also notify owner and create a task for questions; anything else, then notify the owner.
   - Internal notifications must include the contact's name, email and conversation link, not a generic message.
7. **Audience**: a smart list or segment: has email AND not tagged agent or realtor AND not unsubscribed AND not bounced (plus not client if the owner excludes clients). Verify the count.

## Weekly steps (agent)
1. Upload the graphic to the media library; use the hosted URL (not an external link).
2. Update dotw_hero_descriptor, dotw_hero_price, dotw_week_label, and the hero trigger link's redirect to this week's listing link. Read each back to verify.
3. Remove the dotw-details-sent tag from last week's recipients (so new replies get the new listing).
4. Create the campaign as a DRAFT from the filled HTML (do not paste unfilled {{TEMPLATE}} placeholders; the tool treats double braces as merge fields and blanks them). HighLevel needs the sub-account user id and timezone on create.
5. Set subject, preview text, from, reply-to. Turn on resend to unopened ({{dotw_resend_hours}} hours, same subject) and click tracking.
6. Estimate recipients against the audience segment.
7. Send a test to {{dotw_test_recipient}} (tests are rate-limited; acceptance is not delivery).
8. Stop. Report to the owner. Schedule only after explicit approval. If the time changes, rebuild the audience (rescheduling can wipe it) and re-check the count.

## Deliverability notes
Expect promotions-tab placement for designed emails; a plain-text-style variant can be tested if the owner wants. Watch bounces and unsubscribes on the first sends of a cold list; clean bounced contacts afterwards.

## Other tools
- **Follow Up Boss**: no built-in broadcast designer comparable to the above; pair with its email marketing integration or the CRM layer the owner uses, and log events back (crm-campaign-logging.md).
- **Mailchimp or similar**: works if the owner provides API access; custom-code editors often refuse automated input, so use the API, not the browser.
- **No usable campaign tool** (none, not connected, or it cannot create draft campaigns): use the paste-ready fallback in SKILL.md step 11. Give the owner the subject, preview text (preheader), filled HTML, the body as copyable text, and the image files, so they can paste it into their own sending tool.
- Whatever the tool: draft only, test to the owner, never send without approval, keep the reply path threaded so automations fire.
