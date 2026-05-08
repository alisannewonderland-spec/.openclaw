import os
from pathlib import Path
from google_auth_oauthlib.flow import InstalledAppFlow

CLIENT_FILE = Path.home() / ".openclaw/credentials/google/ella-google-drive-oauth-client.json"
TOKEN_FILE = Path.home() / ".openclaw/credentials/google/ella-gmail-send-token.json"

SCOPES = ["https://www.googleapis.com/auth/gmail.send"]

flow = InstalledAppFlow.from_client_secrets_file(str(CLIENT_FILE), SCOPES)

print("Open a separate Mac terminal and run:")
print("ssh -N -L 8092:localhost:8092 nate@164.90.141.229")
print()
print("Then open the Google login URL shown below.")
print("IMPORTANT: choose the new Ella Gmail account.")

creds = flow.run_local_server(
    port=8092,
    access_type="offline",
    prompt="consent",
    open_browser=False,
)

TOKEN_FILE.parent.mkdir(parents=True, exist_ok=True)
TOKEN_FILE.write_text(creds.to_json())
os.chmod(TOKEN_FILE, 0o600)

print(f"Saved Gmail token to {TOKEN_FILE}")
