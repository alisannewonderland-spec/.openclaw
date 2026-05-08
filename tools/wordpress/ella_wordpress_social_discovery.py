#!/usr/bin/env python3
import os
import json
import requests
from dotenv import load_dotenv

load_dotenv()

site = os.getenv("WP_SITE_URL", "").rstrip("/")
user = os.getenv("WP_USER")
password = os.getenv("WP_APP_PASSWORD")

if not all([site, user, password]):
    raise SystemExit("ERROR: Missing WP_SITE_URL, WP_USER, or WP_APP_PASSWORD in .env")

auth = (user, password)

PAGE_ID = 175
MEDIA_ID = 436

paths = [
    f"/wp/v2/pages/{PAGE_ID}?context=edit",
    f"/wp/v2/media/{MEDIA_ID}?context=edit",
    "/wp/v2/settings",
    "/wp/v2/types/page?context=edit",
    "/wp/v2/themes?status=active",
    "/wp/v2/plugins",
    "/wp/v2/search?search=social",
    "/wp/v2/search?search=preview",
    "/wp/v2/search?search=og:image",
]

print("WORDPRESS SOCIAL PREVIEW DISCOVERY")
print("=" * 80)
print(f"Site: {site}")
print(f"Homepage/page target: {PAGE_ID}")
print(f"Media target: {MEDIA_ID}")
print()

for path in paths:
    url = site + "/wp-json" + path
    try:
        r = requests.get(url, auth=auth, timeout=30)
        print(path, r.status_code)

        if r.status_code == 200:
            data = r.json()

            if isinstance(data, dict):
                keys = list(data.keys())
                print("Keys:", ", ".join(keys[:40]))

                if "meta" in data:
                    print("Meta:", json.dumps(data.get("meta"), indent=2)[:1200])

                if "featured_media" in data:
                    print("featured_media:", data.get("featured_media"))

                if "title" in data:
                    print("Title:", data.get("title"))

                if "source_url" in data:
                    print("Media URL:", data.get("source_url"))

            elif isinstance(data, list):
                print("Items:", len(data))
                for item in data[:5]:
                    if isinstance(item, dict):
                        print("-", item.get("name") or item.get("title", {}).get("rendered") or item.get("slug") or item.get("id"))

        else:
            print("Response:", r.text[:500])

    except Exception as e:
        print(path, "ERROR", e)

    print("-" * 80)

# Discover registered routes that might expose SEO/social settings.
print()
print("ROUTE DISCOVERY: possible SEO/social/theme endpoints")
print("=" * 80)

root = requests.get(site + "/wp-json", auth=auth, timeout=30)
print("/wp-json", root.status_code)

if root.status_code == 200:
    data = root.json()
    routes = data.get("routes", {})
    keywords = [
        "seo", "yoast", "rank", "aioseo", "opengraph", "open-graph",
        "social", "twitter", "og", "theme", "customize", "option", "settings"
    ]

    matches = []
    for route in routes.keys():
        route_l = route.lower()
        if any(k in route_l for k in keywords):
            matches.append(route)

    for route in sorted(matches):
        print(route)

print()
print("DISCOVERY COMPLETE — no changes were made.")
