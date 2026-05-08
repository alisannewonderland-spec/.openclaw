# Private Credential Inventory

## Purpose
Track where critical credentials and tokens live without storing raw secret values in GitHub backup.

## Google
- Gmail send/read token path: `~/.openclaw/credentials/google/`
- Google Drive token path: `~/.openclaw/credentials/google/`
- Google Sheets token path: `~/.openclaw/credentials/google/`

## Local tool env files
- Airtable env: `~/.openclaw/tools/airtable/.env`
- Twilio env: `~/.openclaw/tools/twilio/.env`
- Web search env: `~/.openclaw/tools/web-search/.env`
- Reverse image search env: `~/.openclaw/tools/reverse-image-search/.env`
- WordPress env: `~/.openclaw/tools/wordpress/.env`

## Rule
- Do not store raw secret values in normal GitHub backup
- Preserve file locations, ownership, and restore requirements
- Restore secrets from a separate private backup path

## Needed private backup layer
A separate private backup should preserve:
- credential files
- token JSON files
- `.env` files
- app passwords and API keys
- any local-only secret material required for helper scripts
