#!/usr/bin/env python3
import os
import re
import sys
import html
import requests
from dotenv import load_dotenv

load_dotenv()

site = os.getenv("WP_SITE_URL")
user = os.getenv("WP_USER")
password = os.getenv("WP_APP_PASSWORD")

if not all([site, user, password]):
    print("ERROR: Missing WordPress credentials in .env")
    sys.exit(1)

query = " ".join(sys.argv[1:]).strip()

params = {
    "per_page": 20,
    "orderby": "modified",
    "order": "desc",
}

if query:
    params["search"] = query

url = f"{site.rstrip('/')}/wp-json/wp/v2/pages"

r = requests.get(url, params=params, auth=(user, password), timeout=30)

print("Status:", r.status_code)

if r.status_code != 200:
    print(r.text)
    sys.exit(1)

pages = r.json()

print(f"WordPress pages found: {len(pages)}")
print("=" * 80)

for page in pages:
    title = html.unescape(re.sub("<[^>]+>", "", page.get("title", {}).get("rendered", "")))
    excerpt = html.unescape(re.sub("<[^>]+>", "", page.get("excerpt", {}).get("rendered", ""))).strip()

    print()
    print("ID:", page.get("id"))
    print("Title:", title)
    print("Slug:", page.get("slug"))
    print("Status:", page.get("status"))
    print("Modified:", page.get("modified"))
    print("Link:", page.get("link"))
    if excerpt:
        print("Excerpt:", excerpt[:400])
