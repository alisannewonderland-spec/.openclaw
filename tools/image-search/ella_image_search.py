#!/usr/bin/env python3
import os
import sys
import requests
from pathlib import Path
from dotenv import load_dotenv

# Reuse existing Tavily key from web-search tool
load_dotenv(Path.home() / ".openclaw/tools/web-search/.env")
load_dotenv()

api_key = os.getenv("TAVILY_API_KEY")
if not api_key:
    print("ERROR: Missing TAVILY_API_KEY", file=sys.stderr)
    sys.exit(1)

query = " ".join(sys.argv[1:]).strip()
if not query:
    print("Usage: ella_image_search.py <search query>", file=sys.stderr)
    sys.exit(1)

url = "https://api.tavily.com/search"

payload = {
    "api_key": api_key,
    "query": query,
    "search_depth": "basic",
    "include_images": True,
    "include_image_descriptions": True,
    "include_answer": False,
    "max_results": 5
}

response = requests.post(url, json=payload, timeout=30)

print("Status:", response.status_code)

if response.status_code != 200:
    print(response.text)
    sys.exit(1)

data = response.json()
images = data.get("images", [])
results = data.get("results", [])

print(f"IMAGE SEARCH: {query}")
print(f"Images found: {len(images)}")
print("=" * 80)

for i, img in enumerate(images[:10], start=1):
    if isinstance(img, dict):
        print(f"\n{i}. Image URL: {img.get('url')}")
        if img.get("description"):
            print(f"Description: {img.get('description')}")
    else:
        print(f"\n{i}. Image URL: {img}")

print("\nRELATED SOURCES")
print("=" * 80)

for i, result in enumerate(results[:5], start=1):
    print(f"\n{i}. {result.get('title')}")
    print(result.get("url"))
