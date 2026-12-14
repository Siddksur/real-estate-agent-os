# Copy rules and layout (locked)

## Voice
Plain and confident. Short sentences; numbers do the persuading. Curious, not clickbait. Human: written as the owner, signed "{{signoff_name}}". No filler ("the honest truth"). No em dashes anywhere in reader-facing copy.

## Copy rules
| Rule | Detail |
|---|---|
| No street address | Never in copy, headings, captions or alt text. Name the area by a well-known neighbourhood or major intersection (for example "near Main St and 5th Ave"), never an obscure MLS district code or community name. |
| No MLS number | Only in 1:1 replies. |
| Prices visible | Always, bold, in the accent colour {{brand_accent_color}}. |
| Lead with dollars | "$60K price drop" beats "6% below". Use dollar figures in the subject too. |
| No offer-date language | Never mention offer dates (also called offer review or offer presentation dates), pre-emptive offers, or "offers anytime", not even as a selling point. |
| Subject | Must contain the exact phrase "{{dotw_subject_phrase}}" (the reply router depends on it; some tools match case-sensitively). Pattern: "Deal of the week: <area> <property type>, <dollar figure> price drop". No street address. |
| Preview text | Always set; one curiosity line that does not repeat the subject. |
| Calls to action | One button only: "Talk to us" linking to the booking page. Under the image, bold accent-colour text: "Reply for full details". Standing line: "Want full details or a showing? Just reply to this email." |
| Links | Only the Talk to us button and the unsubscribe link. No mailto links (they open a new thread, so reply automations and STOP handling never fire). |
| Images | Mystery graphic only. Never another agent's listing photo; blurring a real listing photo does not solve consent. |

## Layout order (template.html)
Logo, thin divider, headline "Deal of the week", subheading "Here is this week's best below-market pick.", area descriptor (above the image), mystery graphic, price with short type line, "Why it is a deal" (3 bullets: the cut, the value gap, days on market or terms), one details line with an honest caveat, red "Reply for full details", standing reply line, Talk to us button, sign-off, footer with team and brokerage line, brokerage address and unsubscribe link.

Container 600 px, white, page background light grey, 40 px side padding (20 px on mobile). Font stack Helvetica, Arial, sans-serif.

## Pre-send checklist
- [ ] No street address, MLS number or offer-date language anywhere (fill_template.py warns on address-like text).
- [ ] Prices bold in the accent colour; dollar figures lead.
- [ ] Subject contains "{{dotw_subject_phrase}}"; preview text set.
- [ ] Only links: Talk to us and unsubscribe. No mailto.
- [ ] Footer has the brokerage line and address required by advertising and anti-spam rules in {{jurisdiction}}.
- [ ] Image URLs are hosted by the sending tool and load.
- [ ] Renders in a web mail client and a desktop mail app (long words wrap; tables do not overflow).

## Mystery graphics
AI-generated (built-in image generation), consent-free property photo matching the type (detached/single-family, semi/twin/duplex, townhouse, condo), saved in `re-team/dotw/bases/` and reused; if image generation is unavailable, a plain Pillow-made base, heavily blurred and darkened, white padlock, caption "Reply for full details". One graphic per email; regenerate a base if the type is missing. Alt text: "Deal of the week: reply for full details". The base must read as the right property type at a glance.
