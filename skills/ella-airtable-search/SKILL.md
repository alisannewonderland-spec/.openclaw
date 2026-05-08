---
name: ella-airtable-search
description: Read-only Airtable search for Alisanne's Round Top 2026 Spring Leads base. Use when the user asks to search Airtable, Round Top leads, client names, cities, phone numbers, emails, dates met, or lead records. Runs the existing local command /home/nate/bin/ella-airtable-search "<query>" and returns matching records.
---

# Ella Airtable Search

Use this skill when Ella needs to search Alisanne's Airtable Round Top 2026 Spring Leads base.

Run this command:

/home/nate/bin/ella-airtable-search "<query>"

Return matching records with full name, record ID, cell phone, email, mailing city, and date met.

Rules:
- Read-only only.
- Never expose the Airtable token.
- Never read or display the .env file.
- Never create, edit, delete, or update Airtable records.
- Do not use web search for Airtable searches.
- Use only the existing command at /home/nate/bin/ella-airtable-search.
