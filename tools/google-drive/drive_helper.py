#!/usr/bin/env python3

from pathlib import Path
import argparse

from google.oauth2.credentials import Credentials
from google_auth_oauthlib.flow import InstalledAppFlow
from googleapiclient.discovery import build

BASE_DIR = Path.home() / ".openclaw/credentials/google"
CLIENT_SECRET_FILE = BASE_DIR / "ella-google-drive-oauth-client.json"
TOKEN_FILE = BASE_DIR / "ella-google-drive-token.json"

SCOPES = [
    "https://www.googleapis.com/auth/drive.metadata.readonly",
    "https://www.googleapis.com/auth/drive.readonly",
    "https://www.googleapis.com/auth/drive.file",
]

def get_drive_service():
    creds = None

    if TOKEN_FILE.exists():
        creds = Credentials.from_authorized_user_file(str(TOKEN_FILE), SCOPES)

    if not creds or not creds.valid:
        if not CLIENT_SECRET_FILE.exists():
            raise FileNotFoundError(f"Missing OAuth client file: {CLIENT_SECRET_FILE}")

        flow = InstalledAppFlow.from_client_secrets_file(
            str(CLIENT_SECRET_FILE),
            SCOPES
        )

        print("")
        print("Starting Google Drive OAuth login.")
        print("If this is running on the VPS, use an SSH tunnel from your Mac:")
        print("")
        print("ssh -L 8091:localhost:8091 nate@164.90.141.229")
        print("")
        print("Then open the Google login URL shown below in your Mac browser.")
        print("")

        creds = flow.run_local_server(
            host="localhost",
            port=8091,
            open_browser=False,
            prompt="consent"
        )

        TOKEN_FILE.write_text(creds.to_json())
        TOKEN_FILE.chmod(0o600)
        print(f"Saved Drive token to: {TOKEN_FILE}")

    return build("drive", "v3", credentials=creds)

def list_files(limit=10):
    service = get_drive_service()

    results = service.files().list(
        pageSize=limit,
        fields="files(id, name, mimeType, modifiedTime)",
        orderBy="modifiedTime desc"
    ).execute()

    files = results.get("files", [])

    if not files:
        print("No files found.")
        return

    print(f"Latest {len(files)} Google Drive files:")
    for f in files:
        print(f"- {f['name']} | {f['mimeType']} | {f['id']}")

def main():
    parser = argparse.ArgumentParser(description="Ella Google Drive helper")
    parser.add_argument("command", choices=["auth", "list"], help="Command to run")
    parser.add_argument("--limit", type=int, default=10, help="Number of files to list")
    args = parser.parse_args()

    if args.command == "auth":
        get_drive_service()
        print("Google Drive authentication complete.")

    elif args.command == "list":
        list_files(args.limit)

if __name__ == "__main__":
    main()
