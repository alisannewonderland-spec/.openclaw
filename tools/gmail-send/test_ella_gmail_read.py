#!/usr/bin/env python3
import os
from pathlib import Path
from google.auth.transport.requests import Request
from google.oauth2.credentials import Credentials
from googleapiclient.discovery import build

TOKEN_FILE = Path.home() / ".openclaw/credentials/google/ella-gmail-read-send-token.json"

SCOPES = [
    "https://www.googleapis.com/auth/gmail.send",
    "https://www.googleapis.com/auth/gmail.readonly",
]

creds = Credentials.from_authorized_user_file(str(TOKEN_FILE), SCOPES)

if creds.expired and creds.refresh_token:
    creds.refresh(Request())
    TOKEN_FILE.write_text(creds.to_json())
    os.chmod(TOKEN_FILE, 0o600)

service = build("gmail", "v1", credentials=creds)

results = service.users().messages().list(
    userId="me",
    q="in:inbox newer_than:14d",
    maxResults=10
).execute()

messages = results.get("messages", [])

print("Inbox messages found:", len(messages))

for i, msg in enumerate(messages, start=1):
    full = service.users().messages().get(
        userId="me",
        id=msg["id"],
        format="metadata",
        metadataHeaders=["From", "Subject", "Date"]
    ).execute()

    headers = {h["name"]: h["value"] for h in full.get("payload", {}).get("headers", [])}

    print()
    print(f"{i}.")
    print("From:", headers.get("From", ""))
    print("Subject:", headers.get("Subject", ""))
    print("Date:", headers.get("Date", ""))
    print("Snippet:", full.get("snippet", ""))
