---
name: ella-email-read
description: Read Ella's Gmail inbox/replies using the Gmail read/send token. Use when the user asks whether Ella received replies, asks Ella to check her inbox, check recent emails, check replies to messages Ella sent, or summarize recent internal email replies. Runs /home/nate/bin/ella-email-read "<gmail search query>".
---

# Ella Email Read

Use this skill when Ella needs to check her Gmail inbox or recent replies.

Run:

/home/nate/bin/ella-email-read "in:inbox newer_than:14d"

Examples:

/home/nate/bin/ella-email-read "from:nathanbatiste1976@gmail.com newer_than:14d"

/home/nate/bin/ella-email-read "in:inbox subject:test newer_than:14d"

Rules:
- Use Gmail read-only behavior.
- Do not expose OAuth tokens or credentials.
- Do not read or display token files.
- Do not expose private email contents unless the user specifically asks.
- Prefer summaries: sender, subject, date, and short snippet.
- This reads Ella's Gmail account only, not Alisanne's Gmail.
