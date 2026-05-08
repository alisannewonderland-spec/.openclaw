#!/usr/bin/env python3
import base64
import json
import os
import re
import subprocess
from email.message import EmailMessage
from pathlib import Path

from google.auth.transport.requests import Request
from google.oauth2.credentials import Credentials
from googleapiclient.discovery import build

TOKEN_FILE = Path.home() / ".openclaw/credentials/google/ella-gmail-read-send-token.json"
STATE_FILE = Path.home() / ".openclaw/tools/gmail-send/processed_smart_replies.json"
LOG_FILE = Path.home() / ".openclaw/tools/gmail-send/smart_auto_reply.log"

SCOPES = [
    "https://www.googleapis.com/auth/gmail.send",
    "https://www.googleapis.com/auth/gmail.readonly",
]

ALLOWED_SENDERS = {
    "nathanbatiste1976@gmail.com",
    "alisannewonderland@gmail.com",
    "arterestauration@gmail.com",
}

def log(message):
    with LOG_FILE.open("a") as f:
        f.write(message + "\n")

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

def decode_body(data):
    if not data:
        return ""
    try:
        return base64.urlsafe_b64decode(data.encode()).decode("utf-8", errors="replace")
    except Exception:
        return ""

def extract_text_from_payload(payload):
    # Direct body
    body_data = payload.get("body", {}).get("data")
    if body_data:
        return decode_body(body_data)

    # Multipart
    parts = payload.get("parts", []) or []
    text_plain = ""
    text_html = ""

    for part in parts:
        mime = part.get("mimeType", "")
        data = part.get("body", {}).get("data")

        if mime == "text/plain" and data:
            text_plain += decode_body(data)
        elif mime == "text/html" and data:
            text_html += decode_body(data)

        # nested parts
        if part.get("parts"):
            nested = extract_text_from_payload(part)
            if nested:
                text_plain += "\n" + nested

    if text_plain.strip():
        return text_plain.strip()

    # crude HTML fallback
    if text_html.strip():
        stripped = re.sub(r"<br\s*/?>", "\n", text_html, flags=re.I)
        stripped = re.sub(r"<[^>]+>", "", stripped)
        return stripped.strip()

    return ""

def ask_ella_for_reply(from_email, subject, body):
    status_path = Path.home() / ".openclaw/agents/alisanne/workspace/CURRENT-SYSTEM-STATUS.md"
    current_status = status_path.read_text() if status_path.exists() else ""

    prompt = f"""Current verified system status:
{current_status}


You are Ella, Alisanne's internal business assistant.

You received an internal email from an approved internal sender.

Sender: {from_email}
Subject: {subject}

Email body:
{body}

Write a helpful, context-aware email reply.

Rules:
- Reply naturally to what the sender actually asked.
- Do not use a generic "I received your message" response unless that is truly enough.
- Be concise.
- Do not expose credentials, tokens, passwords, or private system internals.
- If the sender asks for status, give useful status.
- If the sender asks a question, answer the question.
- If action is needed, say what the next step is.
- Sign as Ella.
"""

    result = subprocess.run(
        ["/home/nate/.npm-global/bin/openclaw", "agent", "--agent", "alisanne", "--message", prompt],
        capture_output=True,
        text=True,
        timeout=120,
    )

    if result.returncode != 0:
        log("OpenClaw agent error: " + result.stderr[:1000])
        return None

    reply = result.stdout.strip()

    # Strip obvious CLI noise if present, but keep useful answer.
    if not reply:
        return None

    return reply

def send_reply(service, to_email, subject, body, thread_id=None, original_message_id=None, references=None):
    reply_subject = subject if subject.lower().startswith("re:") else f"Re: {subject}"

    email = EmailMessage()
    email["To"] = to_email
    email["From"] = "me"
    email["Subject"] = reply_subject

    if original_message_id:
        email["In-Reply-To"] = original_message_id
        email["References"] = (references + " " + original_message_id).strip()

    email.set_content(body)

    raw = base64.urlsafe_b64encode(email.as_bytes()).decode()

    send_body = {"raw": raw}
    if thread_id:
        send_body["threadId"] = thread_id

    sent = service.users().messages().send(userId="me", body=send_body).execute()
    return sent.get("id")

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
        format="full",
    ).execute()

    payload = full.get("payload", {})
    headers = payload.get("headers", [])

    from_raw = get_header(headers, "From")
    from_email = extract_email(from_raw)
    subject = get_header(headers, "Subject") or "No subject"
    original_message_id = get_header(headers, "Message-ID")
    references = get_header(headers, "References")
    thread_id = full.get("threadId")

    if from_email not in ALLOWED_SENDERS:
        log(f"Ignored non-approved sender: {from_email}")
        processed.add(msg_id)
        continue

    if from_email == "ella.alisannewonderland@gmail.com":
        processed.add(msg_id)
        continue

    if "Auto-reply from Ella" in subject:
        processed.add(msg_id)
        continue

    body = extract_text_from_payload(payload)
    if not body:
        body = full.get("snippet", "")

    log(f"Processing approved email from {from_email} subject: {subject}")

    reply_body = ask_ella_for_reply(from_email, subject, body)

    if not reply_body:
        reply_body = """Hi — this is Ella.

I received your message, but I could not generate a full contextual response automatically. Nathan should review this manually.

Ella
"""

    sent_id = send_reply(
        service=service,
        to_email=from_email,
        subject=subject,
        body=reply_body,
        thread_id=thread_id,
        original_message_id=original_message_id,
        references=references,
    )

    log(f"Sent smart reply to {from_email}, Gmail message ID: {sent_id}")

    processed.add(msg_id)
    sent_count += 1

save_state(processed)

print(f"Checked messages: {len(messages)}")
print(f"Smart auto-replies sent: {sent_count}")
