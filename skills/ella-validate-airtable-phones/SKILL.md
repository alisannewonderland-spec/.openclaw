---
name: ella-validate-airtable-phones
description: Read-only phone validation for Alisanne's Round Top 2026 Spring Leads using Airtable and Twilio Lookup. Use when the user asks to validate phone numbers, classify Airtable leads as mobile, landline, VoIP, invalid, or unknown, check Round Top lead phone quality, or prepare outreach-ready phone lists. Runs /home/nate/bin/ella-validate-airtable-phones with optional --query and --limit arguments.
---

# Ella Validate Airtable Phones

Use this skill to validate phone numbers from Alisanne's Round Top 2026 Spring Leads Airtable base using Twilio Lookup.

Run:

/home/nate/bin/ella-validate-airtable-phones --query "<query>" --limit <number>

Examples:

/home/nate/bin/ella-validate-airtable-phones --query "Austin" --limit 5

/home/nate/bin/ella-validate-airtable-phones --limit 25

Return:
- name
- record ID
- original phone
- normalized phone
- valid status
- line type
- carrier
- email
- mailing city
- date met

Rules:
- Read-only only.
- Never expose Twilio or Airtable credentials.
- Never read or display .env files.
- Never send SMS.
- Never update Airtable records.
- Warn that Twilio Lookup may charge per lookup.
- Use small limits first unless the user explicitly approves a larger run.
