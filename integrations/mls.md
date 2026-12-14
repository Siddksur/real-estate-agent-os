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
