# MLS access

## Principles
- The MLS login belongs to the client. They save it in the vault through the platform's sign-in tools; never in chat or files.
- Use browser help only for what the MLS allows members to do, and follow the board's rules on automated access and on advertising other brokerages' listings.
- Never trigger repeated sign-in codes. Sessions usually expire; a scheduled run must handle "code needed" gracefully.

## Setup steps (with the client)
1. Find the MLS sign-in page the client normally uses (many boards route through a single sign-on portal; confirm the URL with the client because look-alike domains exist).
2. The client saves the username and password or PIN in the vault.
3. Sign-in code: ask how it arrives (text, email, authenticator app).
   - Email: the agent reads the newest code email if the client allows it.
   - Text: the client may forward those texts to the work inbox; then the agent reads them. Otherwise the agent asks the client once, when needed.
   - Authenticator app: the client must be present; schedule MLS work for a time they are usually available.
4. Do one supervised sign-in and a test search. Record `mls_login_method` in the profile (method only, no secrets).
5. Accept terms of use only with the client's yes.

## What the team uses
- Search with filters (areas, type, price, status, recent price changes), listing details and remarks, sold comparables, and the MLS's client share links.
- For replies to the public, prefer a public listing link over a members-only link.

## When it fails
Login rejected: report and offer to update the saved login. Code needed in a scheduled run: report once and stop. MLS blocks automation: tell the client; Deal of the Week can run from listings the client exports or alerts they forward.

## Listing Coordinator: read-only research
The Listing Coordinator ({{mls_name}} via {{mls_system_name}}) uses the same saved login as Deal of the Week and Deals Coordinator; one login serves all three, so do the sign-in setup once.
- **What it does in the MLS:** looks up a subject's listing history, runs separate sold, active, conditional and expired searches, opens listing records and their photo galleries (to look at the photos, never to download or share them), and reads the MLS's public statistics. It never edits a listing, never creates a saved search that sends notifications, never buys reports and never contacts anyone.
- **Photos:** it views gallery images in the live interface for its photo-based assessment. It keeps written observations and MLS references, and keeps photos or screenshots only if the board's licence and the brokerage's rules allow it.
- **Licensing:** ask the client whether their board or brokerage restricts storing MLS data or photos outside the MLS. Record the answer in re-team/knowledge/licensing-note.md. If unclear, the agent keeps derived notes and references only.
- **Sign-in codes (recap):** the agent reads a one-time code from the work inbox only if the client set up forwarding and gave consent; otherwise it asks once. It never triggers repeat codes and never stores a code.
- **Statistics source:** record the board or association that publishes official market reports ({{mls_board_name}}) so the agent can cite it.
- **No MLS access:** the Listing Coordinator still works from exports, listing sheets and public data the client provides, and labels results "no live MLS verification".
