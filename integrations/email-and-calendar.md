# Email and calendar

## Which connector
- Gmail or Google Workspace: use the Gmail connector and the Google Calendar connector. If the client has several Google accounts, connect the one that holds real estate work; extra accounts can be added as separate connections.
- Outlook or Microsoft 365: use the Outlook connector (mail and calendar).
- Check first whether a connector is already connected and which account it is. Connectors can be on a different account than you expect; confirm with a read (the account's own address).

## Connect
Offer the connector; the client finishes the connect card. Never ask for the password in chat.

## Verify (read-only)
- Mail: read the subject and date of the newest message in the inbox.
- Calendar: list today's events (titles only in the log).

## Permissions the team uses
Read and search mail; read attachments; create drafts only when the platform's approval flow needs it; never send without approval. Calendar: read; create events only after approval.

## Sign-in code forwarding (optional, the client sets it up)
Many MLS and CRM logins send a one-time code by text or email. If the client agrees, they can forward those codes to the work inbox (a phone message-forwarding rule or an email filter). Agents then read the newest code email themselves and never ask for or re-trigger codes. Record the method in the profile (`mls_login_method`). This is optional; without it, the agent asks the client once when a code is needed.

## CRM email sync
Some CRMs (for example HighLevel) can two-way sync a Gmail or Outlook mailbox so client emails log automatically. Set it up in the CRM's settings with the client signed in. Emails to people who are not CRM contacts still need a manual note.
