#!/usr/bin/env python3
import os
import sys
import requests
from dotenv import load_dotenv

load_dotenv()

site = os.getenv("WP_SITE_URL")
user = os.getenv("WP_USER")
password = os.getenv("WP_APP_PASSWORD")

if not all([site, user, password]):
    print("ERROR: Missing WordPress credentials in .env")
    sys.exit(1)

url = f"{site.rstrip('/')}/wp-json/wp/v2/pages"

payload = {
    "title": "Ella API Write Test - Safe Draft",
    "content": "<p>This is a safe draft page created to confirm WordPress API write access for Ella. It should not be published.</p>",
    "status": "draft"
}

r = requests.post(url, json=payload, auth=(user, password), timeout=30)

print("Status:", r.status_code)

if r.status_code not in (200, 201):
    print(r.text)
    sys.exit(1)

data = r.json()

print("WRITE ACCESS CONFIRMED")
print("Draft page ID:", data.get("id"))
print("Title:", data.get("title", {}).get("rendered"))
print("Status:", data.get("status"))
print("Edit link:", data.get("link"))
