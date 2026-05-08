#!/usr/bin/env python3
import base64
import os
import sys
from email.message import EmailMessage
from pathlib import Path

from google.auth.transport.requests import Request
from google.oauth2.credentials import Credentials
from googleapiclient.discovery import build

TOKEN_FILE = Path.home() / ".openclaw/credentials/google/ella-gmail-send-token.json"
SCOPES = ["https://www.googleapis.com/auth/gmail.send"]

ALLOWED_RECIPIENTS = {
    "nathanbatiste1976@gmail.com",
    "alisannewonderland@gmail.com",
    "arterestauration@gmail.com",
    "nora.link.19@gmail.com",
}

if len(sys.argv) < 4:
    print('Usage: ella_gmail_send.py recipient@example.com "Subject" "Body text"')
    sys.exit(1)

to_email = sys.argv[1].strip().lower()
subject = sys.argv[2]
body = sys.argv[3]

if to_email not in ALLOWED_RECIPIENTS:
    print(f"BLOCKED: recipient not on approved internal list: {to_email}")
    sys.exit(1)

creds = Credentials.from_authorized_user_file(str(TOKEN_FILE), SCOPES)

if creds.expired and creds.refresh_token:
    creds.refresh(Request())
    TOKEN_FILE.write_text(creds.to_json())
    os.chmod(TOKEN_FILE, 0o600)

service = build("gmail", "v1", credentials=creds)

msg = EmailMessage()
msg["To"] = to_email
msg["From"] = "me"
msg["Subject"] = subject
msg.set_content(body)

encoded = base64.urlsafe_b64encode(msg.as_bytes()).decode()
sent = service.users().messages().send(userId="me", body={"raw": encoded}).execute()

print("Sent email.")
print("To:", to_email)
print("Subject:", subject)
print("Gmail message ID:", sent.get("id"))
