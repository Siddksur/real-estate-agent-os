---
name: re-deal-coordination
description: >-
  Deals Coordinator. Use to build and maintain the deadline-first board of every active transaction from deal folders and deal email: key dates, parties, deposits, conditions/contingencies, missing paperwork and compliance gaps, plus the daily deadline digest.
---

# Deal coordination

## Sources (read-only)
1. Deal file storage ({{deals_storage}}, folder {{deals_folder}}): one folder per deal is typical. Read purchase agreements (in Ontario: Agreement of Purchase and Sale), amendments, waivers, notices of fulfillment/contingency removals, schedules, deposit receipts, disclosures, identity verification and receipt-of-funds records, brokerage transaction records (trade records or deal sheets), listing or buyer representation agreements. Cache PDFs in `re-team/deals/files/` to read them (download, then extract text; render pages to images if text extraction fails or handwriting matters).
2. Work email ({{work_email}}), roughly the last 90 days: search for agreement, offer, amendment, waiver, condition, contingency, deposit, closing, inspection, financing, mortgage commitment, status certificate or HOA documents, appraisal, lawyer or attorney, title or escrow company, trade record, deal sheet, brokerage deal admin, e-signature notices.

## The board (`re-team/deals/board.md`)
One row per active deal: property (short form), side (buyer, seller, both), client, other agent, price, key dates (offer accepted, each condition/contingency deadline, deposit due, closing), lawyers or attorneys, title or escrow company, lender, status, missing items, next action, owner (the agent or a teammate on the deal).

## Computing dates
- Use the dates written in the agreement. When a deadline is "N business days" (or "banking days") after acceptance, count business days, skip weekends and public holidays for {{jurisdiction}}, and show your working.
- Handwritten or amended dates win over typed ones; note when a brokerage transaction record disagrees with the agreement.
- Flag anything due within {{deadline_warning_days}} days.

## Compliance checklist per deal (adapt to {{jurisdiction}} and {{brokerage_name}})
Representation agreement; signed agreement and all amendments; condition/contingency waivers, fulfillments or removals; deposit receipt matching amount and payer (third-party payers usually need extra identity records); client identity verification; receipt-of-funds record; brokerage transaction record (deal sheet or trade record) submitted to the brokerage ({{brokerage_deal_system}}); disclosures (family or related-party transactions often need a disclosure and manager approval); lawyer or attorney details on file.

## Digest (daily or as scheduled)
Deadline-first, under one screen: today; this week; waiting on others; compliance gaps; drafts ready for approval. Lead with dates and decisions.

## Rules
Never sign, submit, send, move or delete. Draft replies to lawyers, agents, lenders and clients for approval. After client communications, log via re-crm-logging. Deal documents contain sensitive personal data: keep them in the workspace, never paste ID numbers or bank details into chat.
