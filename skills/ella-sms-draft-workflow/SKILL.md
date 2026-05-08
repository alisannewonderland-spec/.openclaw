---
name: ella-sms-draft-workflow
description: Draft-only SMS workflow for Alisanne using Whisper Flow or Telegram voice commands, Airtable lead search, and Twilio Lookup validation. Use when the user asks Ella to find a contact, validate a phone number, draft an SMS, prepare follow-up texts, or use voice-to-message workflows. This skill must not send SMS.
---

# Ella SMS Draft Workflow

Use this skill when Alisanne or Nathan asks Ella to draft a message using Airtable and Twilio Lookup.

Read the workflow file:

/home/nate/.openclaw/agents/alisanne/workspace/SMS-DRAFT-WORKFLOW.md

Required behavior:

- Search Airtable for the contact or lead.
- Validate the phone number with Twilio Lookup if requested or relevant.
- Classify the number as mobile, landline, VoIP, invalid, unknown, or missing.
- Draft the SMS message.
- Do not send SMS.
- Do not claim SMS sending is live.
- Always wait for explicit approval before any future send.
- Remind the user that A2P approval is still pending if sending is requested.

Required output format:

Contact:
Airtable record:
Phone:
Line type:
Carrier:
SMS-ready status:
Draft message:
Needs approval before sending:
Limitations / notes:
