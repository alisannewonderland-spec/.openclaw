#!/usr/bin/env python3
import base64
import json
import os
import re
from email.message import EmailMessage
from pathlib import Path

from google.auth.transport.requests import Request
from google.oauth2.credentials import Credentials
from googleapiclient.discovery import build

TOKEN_FILE = Path.home() / ".openclaw/credentials/google/ella-gmail-read-send-token.json"
STATE_FILE = Path.home() / ".openclaw/tools/gmail-send/processed_replies.json"

SCOPES = [
    "https://www.googleapis.com/auth/gmail.send",
    "https://www.googleapis.com/auth/gmail.readonly",
]

ALLOWED_SENDERS = {
    "nathanbatiste1976@gmail.com",
    "alisannewonderland@gmail.com",
    "arterestauration@gmail.com",
}

AUTO_REPLY_BODY = """Hi — this is Ella.

I received your message. This confirms I can read incoming email and respond automatically from Ella’s Gmail account.

For now, this auto-reply workflow is limited to approved internal contacts only.
"""

def extract_email(value):
    match = re.search(r"<([^>]+)>", value or "")
    if match:
        return match.group(1).strip().lower()
    return (value or "").strip().lower()

def get_header(headers, name):
    for h in headers:
        if h.get("name", "").lower() == name.lower():
            return h.get("value", "")
    return ""

def load_state():
    if STATE_FILE.exists():
        return set(json.loads(STATE_FILE.read_text()))
    return set()

def save_state(processed):
    STATE_FILE.write_text(json.dumps(sorted(processed), indent=2))
    os.chmod(STATE_FILE, 0o600)

creds = Credentials.from_authorized_user_file(str(TOKEN_FILE), SCOPES)

if creds.expired and creds.refresh_token:
    creds.refresh(Request())
    TOKEN_FILE.write_text(creds.to_json())
    os.chmod(TOKEN_FILE, 0o600)

service = build("gmail", "v1", credentials=creds)

processed = load_state()

results = service.users().messages().list(
    userId="me",
    q="in:inbox newer_than:2d",
    maxResults=10,
).execute()

messages = results.get("messages", [])
sent_count = 0

for msg in messages:
    msg_id = msg["id"]

    if msg_id in processed:
        continue

    full = service.users().messages().get(
        userId="me",
        id=msg_id,
        format="metadata",
        metadataHeaders=["From", "To", "Subject", "Date", "Message-ID", "References"],
    ).execute()

    payload = full.get("payload", {})
    headers = payload.get("headers", [])

    from_raw = get_header(headers, "From")
    from_email = extract_email(from_raw)

    subject = get_header(headers, "Subject") or "No subject"
    original_message_id = get_header(headers, "Message-ID")
    references = get_header(headers, "References")

    if from_email not in ALLOWED_SENDERS:
        processed.add(msg_id)
        continue

    if "Auto-reply from Ella" in subject:
        processed.add(msg_id)
        continue

    reply_subject = subject if subject.lower().startswith("re:") else f"Re: {subject}"

    email = EmailMessage()
    email["To"] = from_email
    email["From"] = "me"
    email["Subject"] = reply_subject

    if original_message_id:
        email["In-Reply-To"] = original_message_id
        email["References"] = (references + " " + original_message_id).strip()

    email.set_content(AUTO_REPLY_BODY)

    raw = base64.urlsafe_b64encode(email.as_bytes()).decode()

    service.users().messages().send(
        userId="me",
        body={
            "raw": raw,
            "threadId": full.get("threadId"),
        },
    ).execute()

    processed.add(msg_id)
    sent_count += 1

save_state(processed)

print(f"Checked messages: {len(messages)}")
print(f"Auto-replies sent: {sent_count}")
