# CROSS-CHANNEL-ARCHITECTURE.md

## Purpose

Make uploads, records, and reusable business context available across all channels without depending on one channel's temporary attachment context.

## Core principle

Different sessions should act like different windows into the same business system, not separate brains.

## What OpenClaw already does

OpenClaw uses one Gateway process that owns session state.
Each session has its own transcript and session metadata.
That is good for conversation separation, but it does not automatically make uploaded files or structured business data shared across channels.

So shared business data must live outside any one chat transcript.

## Recommended shared data layers

### 1. Structured records
Use Airtable as the shared source of truth for:
- contacts
- customers
- leads
- stages
- next actions
- owners
- follow-up dates
- project summaries

Why:
- easy for Nora
- visible to the team
- good for thousands of records
- better than trying to hold raw customer tables in assistant memory

### 2. Shared documents
Use one durable shared file location for uploaded documents.
Recommended options:
- Google Drive folder for business documents
- workspace folder for controlled local processing copies

Suggested local folder structure:
- `shared-intake/`
- `shared-intake/customers/`
- `shared-intake/plans/`
- `shared-intake/pricing/`
- `shared-intake/uploads-from-telegram/`
- `shared-intake/uploads-from-whatsapp/`

Rule:
A file uploaded through any channel should be copied into one known shared location.
Do not rely on channel-only attachments as the lasting copy.

### 3. Stable facts
Use `MEMORY.md` and related markdown only for:
- stable facts
- roles
- business rules
- current priorities
- operating instructions
- durable corrections

Do not put giant raw customer datasets into `MEMORY.md`.

### 4. Daily operational notes
Use `memory/YYYY-MM-DD.md` for:
- what changed
- imports performed
- which files were received
- what still needs processing

### 5. Backup
Keep markdown instructions and architecture docs in GitHub backup.
Do not put sensitive raw customer spreadsheets into GitHub unless explicitly approved and sanitized.

## Channel model

### Current problem
A file uploaded in Nora's session may remain tied to that session context and not become accessible from Nathan's or Alisanne's session.

### Correct model
1. file arrives in any channel
2. file is saved into shared durable storage
3. structured data is imported into Airtable or another approved system
4. important stable facts are written into memory or markdown
5. all channels retrieve from those shared layers

## Practical intake workflow

### For spreadsheets
1. receive spreadsheet in any channel
2. save original file into `shared-intake/customers/`
3. create dated copy if needed
4. review columns and structure
5. import approved structured records into Airtable
6. log the import in `memory/YYYY-MM-DD.md`
7. note status as:
   - received
   - saved
   - reviewed
   - imported
   - verified
   - live

### For plans, PDFs, and bids
1. receive file
2. save to shared intake folder
3. name consistently
4. extract the useful facts or scope summary
5. store project summary in markdown or Airtable
6. keep source file in shared documents location

## Naming and status rules

Always distinguish:
- uploaded
- saved
- reviewed
- imported
- verified
- live

Do not say integrated unless the file was actually processed into a shared usable system.

## Recommended implementation order

### Phase 1
- create shared intake folders in the workspace
- document the intake rules
- decide which data belongs in Airtable versus markdown versus Drive

### Phase 2
- make Nora's spreadsheet import path explicit
- test one file from another channel
- confirm Nathan session and Alisanne session can both use the results

### Phase 3
- add Google Drive or another durable shared document layer if needed
- add repeatable import checklists
- add status reporting for imports

## Proposed source-of-truth split

- Airtable = customers, leads, follow-ups, structured pipeline data
- Google Drive = source documents, plans, PDFs, spreadsheets
- workspace markdown = instructions, rules, summaries, architecture, import logs
- MEMORY.md = stable facts only
- GitHub = versioned backup of safe markdown system files

## Simple rule for the team

If it matters across channels, it must be saved outside the channel.
