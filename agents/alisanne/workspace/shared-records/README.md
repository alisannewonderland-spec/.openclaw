# shared-records

## Purpose

This folder is the local shared operating layer for structured summaries that should be usable across channels.

It is not the raw attachment layer.
That belongs in `shared-intake/`.

It is also not the long-term memory layer.
That belongs in `MEMORY.md` for stable facts.

## What belongs here

- customer summaries
- project summaries
- import logs
- cleaned structured extracts
- channel-independent working records

## What does not belong here

- raw one-channel-only attachments
- giant unreviewed spreadsheets treated as final truth
- secrets
- banking credentials
- undocumented password dumps

## Relationship to other layers

- `shared-intake/` = where files arrive and are saved
- `shared-records/` = cleaned, reusable summaries and structured outputs
- `MEMORY.md` = stable facts and rules
- Airtable = preferred long-term structured system of record for customers and pipeline
- GitHub backup = safe markdown backup layer
