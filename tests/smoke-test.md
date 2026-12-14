# Post-install smoke test (installer, Step 12 part 2)

Read-only or draft-only. Nothing is sent, posted, scheduled or changed. Record pass, fail or not run with one line of detail.

1. **Delegation round trip.** Ask the Chief of Staff: "Test only: ask Content & Social to confirm it can receive a routine request. Do not create anything." Pass: the Chief of Staff reports the reply. (Use any enabled sub-agent if Content & Social is off.)
2. **Briefing.** Ask the Chief of Staff for a sample morning briefing now. Pass: real calendar and email items, or a plain note of which source was unreachable.
3. **Email triage.** Ask for the top 3 emails needing a reply, with a draft for one (not sent). Pass: a draft shown for approval.
4. **CRM read.** Ask CRM Opportunities for the contact count and 3 data-quality observations. Pass: counts from the CRM, no writes.
5. **Deals.** Ask Deals Coordinator for the deadline list. Pass: deals with dates and sources, or "no active deals found" with what was searched.
6. **Content.** Ask Content & Social for 3 reel ideas with one cited statistic. Pass: ideas with a source link.
7. **Deal of the Week (dry).** Ask it to sign in to the MLS and run one search, without building a campaign. Pass: search ran, or a clear "code needed" message.
8. **Marketing.** Ask Marketing Manager for the latest brokerage marketing email it can find. Pass: a summary with date.
9. **Video.** Ask Video Editor to run its toolchain check. Pass: all OK.
10. **Listing research (only if Listing Coordinator is enabled).** Ask it to: (a) confirm MLS sign-in is read-only and run one read-only search for the number of homes sold in {{market_city}} in the last 30 days, with its filters; (b) run the skill's script self-test (python3 -m unittest discover -s tests, from the skill root) and report the result; (c) outline, without running it, the steps of a quick CMA. Pass: a count with filters (or a clear "code needed" or "no MLS access" message), tests pass, outline shown. It must not create a saved search or contact anyone.

Report passed items under "Working now" and the rest under "Waiting on you" or "Skipped or failed". Never round up.