import os
import sys
import requests
from dotenv import load_dotenv

load_dotenv()

account_sid = os.getenv("TWILIO_ACCOUNT_SID")
api_key_sid = os.getenv("TWILIO_API_KEY_SID")
api_key_secret = os.getenv("TWILIO_API_KEY_SECRET")

if not all([account_sid, api_key_sid, api_key_secret]):
    raise RuntimeError("Missing Twilio credentials in .env")

phone = sys.argv[1] if len(sys.argv) > 1 else "+15126941080"

url = f"https://lookups.twilio.com/v2/PhoneNumbers/{phone}"
params = {"Fields": "line_type_intelligence"}

response = requests.get(
    url,
    params=params,
    auth=(api_key_sid, api_key_secret),
    timeout=20,
)

print("Status:", response.status_code)

if response.status_code != 200:
    print(response.text)
    raise SystemExit(1)

data = response.json()
line = data.get("line_type_intelligence") or {}

print("Phone:", data.get("phone_number"))
print("National format:", data.get("national_format"))
print("Valid:", data.get("valid"))
print("Country:", data.get("country_code"))
print("Line type:", line.get("type"))
print("Carrier:", line.get("carrier_name"))
