---
name: ella-reverse-image-search
description: Reverse image search using SerpAPI Google Lens. Use when the user provides an image URL and asks where the image came from, asks to find the source of a photo, magazine/book/source match, visual match, exact match, or Google Lens-style result. Runs /home/nate/bin/ella-reverse-image-search "<public_image_url>".
---

# Ella Reverse Image Search

Use this skill when Ella needs to find where a provided image came from.

Run:

/home/nate/bin/ella-reverse-image-search "<public_image_url>"

Return:
- likely source pages
- exact matches if available
- visual matches
- related content
- best guess source
- confidence level / limitations

Rules:
- This requires a public image URL.
- Do not claim it can reverse-search a private Telegram image unless a public URL is available.
- Do not expose SerpAPI keys.
- Do not read or display .env files.
- Do not use normal text image search when the user asks where a supplied image came from.
