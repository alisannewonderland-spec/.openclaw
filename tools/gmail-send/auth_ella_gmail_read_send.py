import os
from pathlib import Path
from google_auth_oauthlib.flow import InstalledAppFlow

CLIENT_FILE = Path.home() / ".openclaw/credentials/google/ella-google-drive-oauth-client.json"
TOKEN_FILE = Path.home() / ".openclaw/credentials/google/ella-gmail-read-send-token.json"

SCOPES = [
    "https://www.googleapis.com/auth/gmail.send",
    "https://www.googleapis.com/auth/gmail.readonly",
]

flow = InstalledAppFlow.from_client_secrets_file(str(CLIENT_FILE), SCOPES)

print()
print("OAuth server starting on VPS port 8765.")
print("After the URL appears, open a separate Mac terminal and run:")
print("ssh -N -L 8765:localhost:8765 nate@164.90.141.229")
print()
print("Then open the Google URL in Chrome.")
print("Choose Ella's Gmail account.")
print()

creds = flow.run_local_server(
    port=8765,
    access_type="offline",
    prompt="consent",
    open_browser=False,
)

TOKEN_FILE.parent.mkdir(parents=True, exist_ok=True)
TOKEN_FILE.write_text(creds.to_json())
os.chmod(TOKEN_FILE, 0o600)

print(f"Saved Gmail read/send token to {TOKEN_FILE}")
