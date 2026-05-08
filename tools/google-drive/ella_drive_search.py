#!/usr/bin/env python3
import os
import sys
from pathlib import Path

from google.oauth2.credentials import Credentials
from googleapiclient.discovery import build

SCOPES = [
    "https://www.googleapis.com/auth/drive.metadata.readonly",
    "https://www.googleapis.com/auth/drive.readonly",
    "https://www.googleapis.com/auth/drive.file",
]

TOKEN_PATH = Path.home() / ".openclaw/credentials/google/ella-google-drive-token.json"

def escape_drive_query(value: str) -> str:
    return value.replace("\\", "\\\\").replace("'", "\\'")

def main():
    query = " ".join(sys.argv[1:]).strip()

    if not query:
        print("Usage: ella_drive_search.py <search term>")
        sys.exit(1)

    if not TOKEN_PATH.exists():
        print(f"ERROR: Google Drive token not found at {TOKEN_PATH}")
        sys.exit(1)

    creds = Credentials.from_authorized_user_file(str(TOKEN_PATH), SCOPES)
    service = build("drive", "v3", credentials=creds)

    safe_query = escape_drive_query(query)

    drive_query = (
        f"name contains '{safe_query}' "
        "and trashed = false"
    )

    results = service.files().list(
        q=drive_query,
        pageSize=20,
        fields="files(id, name, mimeType, webViewLink, modifiedTime)"
    ).execute()

    files = results.get("files", [])

    print(f"GOOGLE DRIVE SEARCH: {query}")
    print("=" * 80)

    if not files:
        print("No matching files found.")
        return

    for i, file in enumerate(files, start=1):
        print(f"\n{i}. {file.get('name')}")
        print(f"Type: {file.get('mimeType')}")
        print(f"Modified: {file.get('modifiedTime')}")
        print(f"File ID: {file.get('id')}")
        if file.get("webViewLink"):
            print(f"Link: {file.get('webViewLink')}")

if __name__ == "__main__":
    main()
