---
name: ella-web-search
description: Live public web research using the existing local VPS command `/home/nate/bin/ella-search`. Use when Ella needs current web research for public records, permits, companies, people, vendors, competitors, Google listing issues, property research, or other current public-web lookup tasks. This skill is research-only and should return the search answer plus source URLs, titles, and snippets without taking external actions.
---

# Ella Web Search

Use the existing local command only:
- `/home/nate/bin/ella-search "<query>"`

## Rules

- Never print, reveal, inspect, or expose the Tavily API key.
- Never read, print, or display any `.env` file.
- Accept only a search query as input.
- Return only research output:
  - answer
  - source URLs
  - titles
  - snippets
- Do not send messages, make purchases, edit websites, submit forms, or take external actions.

## Workflow

1. Take the user’s research question.
2. Turn it into a clean search query if needed.
3. Run:
   ```bash
   /home/nate/bin/ella-search "<query>"
   ```
4. Summarize the result clearly.
5. Include the useful source links, titles, and snippets when available.
6. If the command fails, report the failure plainly without attempting to inspect secret files or credentials.

## Output style

Default structure:

1. Short answer
2. Best sources
3. Notes or uncertainty

Keep answers concise unless the user asks for depth.
