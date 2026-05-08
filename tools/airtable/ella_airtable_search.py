#!/usr/bin/env python3
import os
import sys
import requests
from dotenv import load_dotenv

load_dotenv()

token = os.getenv("AIRTABLE_PAT")
if not token:
    print("ERROR: Missing AIRTABLE_PAT in .env", file=sys.stderr)
    sys.exit(1)

BASE_ID = "appZXnwvY24GD7C8o"
TABLE_ID = "tbl7wBoXfsqQGLQx1"

query = " ".join(sys.argv[1:]).strip().lower()

url = f"https://api.airtable.com/v0/{BASE_ID}/{TABLE_ID}"
headers = {"Authorization": f"Bearer {token}"}

records = []
params = {"pageSize": 100}

while True:
    response = requests.get(url, headers=headers, params=params, timeout=30)
    if response.status_code != 200:
        print("ERROR:", response.status_code)
        print(response.text)
        sys.exit(1)

    data = response.json()
    records.extend(data.get("records", []))

    offset = data.get("offset")
    if not offset:
        break
    params["offset"] = offset

matches = []

for record in records:
    fields = record.get("fields", {})
    searchable = " ".join(str(v) for v in fields.values()).lower()
    if not query or query in searchable:
        matches.append((record.get("id"), fields))

print(f"AIRTABLE SEARCH: {query or 'ALL RECORDS'}")
print(f"Total records checked: {len(records)}")
print(f"Matches: {len(matches)}")
print("=" * 80)

for i, (record_id, fields) in enumerate(matches[:25], start=1):
    print(f"\n{i}. {fields.get('Full Name', 'No name')}")
    print(f"Record ID: {record_id}")
    print(f"Cell Phone: {fields.get('Cell Phone', '')}")
    print(f"Email: {fields.get('Email', '')}")
    print(f"Mailing City: {fields.get('Mailing City', '')}")
    print(f"Date Met: {fields.get('Date Met', '')}")
