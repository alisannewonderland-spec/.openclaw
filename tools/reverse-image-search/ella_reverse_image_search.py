#!/usr/bin/env python3
import os
import sys
import requests
from dotenv import load_dotenv

load_dotenv()

api_key = os.getenv("SERPAPI_API_KEY")
if not api_key:
    print("ERROR: Missing SERPAPI_API_KEY in .env", file=sys.stderr)
    sys.exit(1)

if len(sys.argv) < 2:
    print("Usage: ella_reverse_image_search.py <public_image_url>", file=sys.stderr)
    sys.exit(1)

image_url = sys.argv[1].strip()

params = {
    "engine": "google_lens",
    "url": image_url,
    "type": "all",
    "api_key": api_key,
    "hl": "en",
    "country": "us",
}

response = requests.get("https://serpapi.com/search", params=params, timeout=60)

print("Status:", response.status_code)

if response.status_code != 200:
    print(response.text)
    sys.exit(1)

data = response.json()

print("REVERSE IMAGE SEARCH")
print("Image URL:", image_url)
print("=" * 80)

search_meta = data.get("search_metadata", {})
print("Search status:", search_meta.get("status"))
print()

sections = [
    ("Exact matches", data.get("exact_matches")),
    ("Visual matches", data.get("visual_matches")),
    ("Related content", data.get("related_content")),
]

found_any = False

for title, items in sections:
    if not items:
        continue

    found_any = True
    print(title.upper())
    print("-" * 80)

    for i, item in enumerate(items[:10], start=1):
        if not isinstance(item, dict):
            continue

        print(f"\n{i}. {item.get('title') or item.get('source') or 'Untitled'}")
        if item.get("link"):
            print("Source page:", item.get("link"))
        if item.get("source"):
            print("Source:", item.get("source"))
        if item.get("thumbnail"):
            print("Thumbnail:", item.get("thumbnail"))
        if item.get("image"):
            print("Image:", item.get("image"))

    print()

if not found_any:
    print("No obvious exact/visual matches returned.")
    print("Raw keys returned:", ", ".join(data.keys()))
