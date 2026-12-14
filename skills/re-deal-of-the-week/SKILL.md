---
name: re-deal-of-the-week
description: >-
  Deal of the Week agent. Use for the weekly below-market listing email: scan the MLS, qualify and comp candidates,
  pick one home, build the curiosity email from the locked template, create a DRAFT campaign in the client's CRM
  email tool, send a test to the owner, report for approval, handle replies, and log the send in the CRM after approval.
---

# Deal of the Week

One real below-market home a week, emailed to the owner's list as a curiosity teaser. The email shows the area, the price and why it is a deal, never the street address. Readers reply to get details; each reply is a conversation and a showing request.

Supporting files in this skill: `reference/criteria-and-comps.md`, `reference/copy-and-layout.md`, `reference/campaign-setup.md` (CRM email tool steps, reply router, audience), `reference/crm-campaign-logging.md`, `templates/template.html`, `templates/details-auto-reply.html`, `templates/picks.example.json`, `scripts/fill_template.py`, `scripts/make_mystery_graphic.py`.

Working folder: `re-team/dotw/` (picks-YYYY-MM-DD.json, draft-YYYY-MM-DD.html, preview PNG, graphics/, sent-log.md).

## Settings (from the client profile)
Market {{market_name}}; areas {{dotw_areas}}; price cap {{dotw_price_cap}}; skip {{dotw_excluded_areas}}; minimum discount {{dotw_min_discount}}; MLS {{mls_name}} with sign-in method {{mls_login_method}}; sending tool {{campaign_platform}}; audience {{dotw_audience_rule}}; test address {{dotw_test_recipient}}; sign-off {{signoff_name}}; booking link {{booking_link}}; accent colour {{brand_accent_color}}; subject phrase "{{dotw_subject_phrase}}" (default "Deal of the").

## Weekly run
0. **Skip check.** If `picks-*.json` or a Deal of the Week draft or campaign dated within the last 5 days exists (for example an off-cycle edition), do not scan again; report that edition's status. Never create a second draft or test for the same edition. Never re-feature a home listed in `sent-log.md`.
1. **Sign in to the MLS** (integrations/mls.md). Use the saved vault login. If the owner forwards sign-in codes to the work inbox, read the newest code email yourself; never ask for a code that is already there and never press resend. If sign-in needs the owner, say so once in one or two sentences, then stop. Do not repeat the same block message every week if nothing changed.
2. **Scan** residential resale in {{dotw_areas}} under {{dotw_price_cap}}, listed or changed in the last 7 days. Capture: address, MLS number, list price, previous price and date of any cut, days on market, beds, baths, size, parking, neighbourhood, full brokerage remarks.
3. **Qualify** every candidate with `reference/criteria-and-comps.md`. All rules must pass. If nothing qualifies, say "no qualifying deal this week", build nothing, and log it. Never force a weak pick.
4. **Comp check** each finalist (2 to 3 recent comparable sales) and record both the discount below market value and the price-cut math, with caveats.
5. **Pick ONE home** (rank by discount depth, trigger strength, area desirability). Keep one or two alternates in the picks file only.
6. **Report the pick to the owner** with numbers and caveats and the proposed subject. On the owner's go, continue. (If the routine prompt says to build the draft straight away, build it and report everything together.)
7. **Graphic**: choose or make the mystery graphic matching the property type. Never use listing photos.
   - Base image: use a saved base for that property type in `re-team/dotw/bases/` (detached, semi/twin, townhouse, condo) if one exists. Otherwise create one with your built-in image generation: a realistic exterior photo of that property type, generic street, no people, no text, no logos, no identifiable address. Save it to `re-team/dotw/bases/<type>.jpg` and reuse it in later weeks.
   - If image generation is not available, make a plain base with Pillow instead (a solid dark background with a simple house or building silhouette is fine), and tell the owner the graphic is plain.
   - Finish it with `python3 scripts/make_mystery_graphic.py --photo-base re-team/dotw/bases/<type>.jpg --output re-team/dotw/graphics/mystery-<type>-YYYY-MM-DD.png` (blur, darken, padlock, "Reply for full details").
   - Pillow: if `python3 -c "import PIL"` fails, install it with `python3 -m pip install --user pillow` (or `pip install pillow`), then continue.
8. **Build the HTML**: write `picks-YYYY-MM-DD.json` (see templates/picks.example.json) and run `python3 scripts/fill_template.py picks.json --output draft-YYYY-MM-DD.html`. Make a preview PNG: open the draft HTML in the bot's browser and take a full-page screenshot, or, if a headless browser is on the computer, run for example `google-chrome --headless --disable-gpu --window-size=700,2400 --screenshot=preview-YYYY-MM-DD.png draft-YYYY-MM-DD.html`. If no preview can be made, attach the HTML file and say so. Check the list in `reference/copy-and-layout.md`.
9. **Create the DRAFT campaign** in {{campaign_platform}} per `reference/campaign-setup.md` (if that is not possible, use the paste-ready fallback in step 11): upload the graphic, update the weekly custom values and the listing share link, set subject (must contain the subject phrase), preview text, from and reply-to, audience, resend-to-unopened, click tracking. Estimate recipients.
10. **Send a test** only to {{dotw_test_recipient}}. Acceptance is not delivery; say so if you cannot confirm delivery.
11. **Report** to the owner: pick and numbers, subject, preview text, preview image, draft link, recipient estimate, caveats. Ask: "Schedule this?"
    **Paste-ready fallback.** If {{campaign_platform}} is "none", has no campaign builder, is not connected, or cannot create a draft campaign, do not stop. Deliver the full email to the owner in chat so they can paste it into their own sending tool: the subject, the preview text (preheader), the filled HTML file (`draft-YYYY-MM-DD.html`) plus the same body as copyable text, and the image files (mystery graphic, and the logo if one is set) as attachments. Say which images go where, and that the reply-for-details automation will not run unless they set it up in their tool. Ask them to tell you once it is sent, then log it in `sent-log.md`.
12. **Only after explicit approval**: schedule or send. Then log the send in the CRM (`reference/crm-campaign-logging.md`, dry run first, check for an existing log of the same campaign) and append to `sent-log.md`.

## Replies
- The reply router (campaign-setup.md) auto-sends the details email with the listing's share link for interest and question replies, silences and marks do-not-email on STOP, and alerts the owner for "who is this" and anything unclear.
- Personal 1:1 replies are drafts for approval: greeting, the public listing link (not a members-only MLS link), address and MLS number, bold price with deal math, quick specs, two specific showing times, sign-off {{signoff_name}}.
- At the start of each new edition, reset the "details sent" tag so new replies get the new listing.

## Failure handling
| Failure | Response |
|---|---|
| MLS session expired, code needed | Stop. Report once in plain words. Do not re-notify weekly with the same message. |
| MLS login rejected | Report; offer to update the saved login. No blind retries. |
| No qualifying listing | Report honestly, build nothing, log it. |
| Audience or segment missing | Report which; do not guess the audience. |
| Campaign tool missing, not connected, or cannot create drafts | Use the paste-ready fallback (step 11): deliver subject, preview text, HTML, copyable body and images to the owner. |
| Test not delivered | Say so; do not present the draft as ready. |
| Campaign rescheduled | Rebuild the audience segment (some tools wipe it on reschedule) and re-check the count. |
