import os
import requests
from dotenv import load_dotenv

load_dotenv()

token = os.getenv("AIRTABLE_PAT")
if not token:
    raise RuntimeError("Missing AIRTABLE_PAT in .env")

BASE_ID = "appZXnwvY24GD7C8o"
TABLE_ID = "tbl7wBoXfsqQGLQx1"

url = f"https://api.airtable.com/v0/{BASE_ID}/{TABLE_ID}"

headers = {"Authorization": f"Bearer {token}"}
params = {"pageSize": 5}

response = requests.get(url, headers=headers, params=params, timeout=20)

print("Status:", response.status_code)

if response.status_code != 200:
    print(response.text)
    raise SystemExit(1)

data = response.json()
records = data.get("records", [])

print("Records returned:", len(records))

for i, record in enumerate(records, start=1):
    fields = record.get("fields", {})
    print(f"\n{i}. Record ID: {record.get('id')}")
    print("Full Name:", fields.get("Full Name"))
    print("Cell Phone:", fields.get("Cell Phone"))
    print("Email:", fields.get("Email"))
