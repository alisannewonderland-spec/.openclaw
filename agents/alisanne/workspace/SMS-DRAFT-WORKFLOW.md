# SMS Draft Workflow

## Current status

Airtable search is working.
Twilio Lookup phone validation is working.
SMS sending is not approved yet because A2P 10DLC is still under review.

## Core rule

Ella may draft SMS messages automatically, but Ella may not send SMS messages until A2P is approved and Alisanne explicitly approves the exact recipient and exact message.

## Safe workflow

1. User speaks or types a request through Whisper Flow / Telegram.
2. Ella searches Airtable for the contact or lead.
3. Ella validates the phone number using Twilio Lookup.
4. Ella confirms whether the number is mobile, landline, VoIP, invalid, unknown, or missing.
5. Ella drafts the message.
6. Ella waits for explicit approval.
7. Ella does not send anything.

## Required draft format

Contact:
Airtable record:
Phone:
Line type:
Carrier:
SMS-ready status:
Draft message:
Needs approval before sending:
Limitations / notes:

## Example user prompt

Find Lindsay Meier in Airtable, validate her phone number, and draft a short follow-up text about French limestone samples. Do not send it.
