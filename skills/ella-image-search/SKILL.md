---
name: ella-image-search
description: Image search using Tavily for public web image results. Use when the user asks to search for photos, images, visual references, inspiration images, product images, architectural photos, stone photos, wood photos, château photos, Monaco images, or Google Images-style results. Runs /home/nate/bin/ella-image-search "<query>" and returns image URLs and descriptions.
---

# Ella Image Search

Use this skill when Ella needs public image/photo search.

Run:

/home/nate/bin/ella-image-search "<query>"

Return:
- image URLs
- image descriptions when available
- related source URLs

Rules:
- Do not claim this is Google Images directly; describe it as public image search through Tavily.
- Do not download images unless specifically asked and safe.
- Do not use image search for private Drive files.
- For private project files, use Google Drive search instead.
