---
name: ella-google-drive-search
description: Read-only Google Drive search using the existing local VPS command `/home/nate/bin/ella-drive-search`. Use when Ella needs to search Alisanne's Google Drive for Drive files, proposals, images, PDFs, Word docs, project folders, client documents, or other stored business files. This skill is Drive-only, not web search, and should return matching file name, type, modified time, file ID, and link when available.
---

# Ella Google Drive Search

Use the existing local command only:
- `/home/nate/bin/ella-drive-search "<query>"`

## Rules

- Never print, reveal, inspect, or expose Google OAuth tokens.
- Never read, print, or display credential JSON files.
- Never open or print file contents unless the user explicitly asks.
- Accept only a Drive search query as input.
- Return only matching metadata when available:
  - file name
  - file type
  - modified time
  - file ID
  - link
- Do not use web search for Drive searches.
- Keep this skill read-only.

## Workflow

1. Take the user's Drive search request.
2. Turn it into a clean Drive query if needed.
3. Run:
   ```bash
   /home/nate/bin/ella-drive-search "<query>"
   ```
4. Return the matching files in a simple list.
5. If no matches are found, say so plainly.
6. If the command fails, report the failure plainly without inspecting secrets or credentials.

## Output style

Default structure:

1. Search term used
2. Matching files
3. Notes or uncertainty

For each matching file, include:
- file name
- file type
- modified time
- file ID
- link if available
