---
name: ella-wordpress-pages
description: Read-only WordPress API access for frenchchateauproject.com. Use when the user asks Ella to inspect, list, search, summarize, or review website pages on the French Chateau Project WordPress site. Runs /home/nate/bin/ella-wordpress-pages with an optional search query.
---

# Ella WordPress Pages

Use this skill to inspect WordPress pages on frenchchateauproject.com.

Run:

/home/nate/bin/ella-wordpress-pages "<optional search query>"

Examples:

/home/nate/bin/ella-wordpress-pages

/home/nate/bin/ella-wordpress-pages "Privacy Policy"

Return:
- page ID
- title
- slug
- status
- modified date
- link
- excerpt

Rules:
- Read-only only.
- Do not edit, publish, delete, or create pages.
- Do not expose the WordPress application password.
- Do not read or display .env files.
- If edits are requested, draft the proposed change first and wait for approval.
