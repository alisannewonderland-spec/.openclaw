#!/usr/bin/env python3
import os
import sys
import argparse
import requests
from pathlib import Path
from dotenv import load_dotenv

# Load Twilio credentials
load_dotenv(Path.home() / ".openclaw/tools/twilio/.env")

# Load Airtable token
load_dotenv(Path.home() / ".openclaw/tools/airtable/.env")

TWILIO_ACCOUNT_SID = os.getenv("TWILIO_ACCOUNT_SID")
TWILIO_API_KEY_SID = os.getenv("TWILIO_API_KEY_SID")
TWILIO_API_KEY_SECRET = os.getenv("TWILIO_API_KEY_SECRET")
AIRTABLE_PAT = os.getenv("AIRTABLE_PAT")

if not all([TWILIO_ACCOUNT_SID, TWILIO_API_KEY_SID, TWILIO_API_KEY_SECRET, AIRTABLE_PAT]):
    print("ERROR: Missing Twilio or Airtable credentials.", file=sys.stderr)
    sys.exit(1)

BASE_ID = "appZXnwvY24GD7C8o"
TABLE_ID = "tbl7wBoXfsqQGLQx1"

parser = argparse.ArgumentParser()
parser.add_argument("--query", default="", help="Optional Airtable search filter, e.g. Austin")
parser.add_argument("--limit", type=int, default=10, help="Number of phone numbers to validate")
args = parser.parse_args()

query = args.query.strip().lower()

# Pull Airtable records
airtable_url = f"https://api.airtable.com/v0/{BASE_ID}/{TABLE_ID}"
headers = {"Authorization": f"Bearer {AIRTABLE_PAT}"}

records = []
params = {"pageSize": 100}

while True:
    r = requests.get(airtable_url, headers=headers, params=params, timeout=30)
    if r.status_code != 200:
        print("AIRTABLE ERROR:", r.status_code)
        print(r.text)
        sys.exit(1)

    data = r.json()
    records.extend(data.get("records", []))

    offset = data.get("offset")
    if not offset:
        break
    params["offset"] = offset

# Filter records
filtered = []
for record in records:
    fields = record.get("fields", {})
    searchable = " ".join(str(v) for v in fields.values()).lower()

    if query and query not in searchable:
        continue

    phone = str(fields.get("Cell Phone", "")).strip()
    if phone:
        filtered.append((record.get("id"), fields, phone))

print(f"Records checked: {len(records)}")
print(f"Records matching query: {len(filtered)}")
print(f"Validating first {min(args.limit, len(filtered))} phone numbers")
print("=" * 80)

validated = 0

for record_id, fields, phone in filtered[:args.limit]:
    lookup_url = f"https://lookups.twilio.com/v2/PhoneNumbers/{phone}"
    lookup_params = {"Fields": "line_type_intelligence"}

    response = requests.get(
        lookup_url,
        params=lookup_params,
        auth=(TWILIO_API_KEY_SID, TWILIO_API_KEY_SECRET),
        timeout=20,
    )

    print()
    print("Name:", fields.get("Full Name", ""))
    print("Record ID:", record_id)
    print("Original phone:", phone)

    if response.status_code != 200:
        print("Lookup status:", response.status_code)
        print("Result: unknown / lookup failed")
        continue

    result = response.json()
    line = result.get("line_type_intelligence") or {}

    print("Normalized phone:", result.get("phone_number"))
    print("National format:", result.get("national_format"))
    print("Valid:", result.get("valid"))
    print("Line type:", line.get("type"))
    print("Carrier:", line.get("carrier_name"))
    print("Email:", fields.get("Email", ""))
    print("Mailing City:", fields.get("Mailing City", ""))
    print("Date Met:", fields.get("Date Met", ""))

    validated += 1

print()
print("=" * 80)
print(f"Validated: {validated}")
