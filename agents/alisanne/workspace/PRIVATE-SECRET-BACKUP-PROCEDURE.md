# Private Secret Backup Procedure

## Purpose
Back up critical secret material needed to restore the Ella / Alisanne OpenClaw system without placing raw secrets into the GitHub backup repository.

## What belongs in the private secret backup
- Google OAuth token JSON files in `~/.openclaw/credentials/google/`
- Local `.env` files under `~/.openclaw/tools/`
- WordPress application-password storage if persisted locally
- Any API keys or secret-bearing local config files needed for helper scripts
- Any future private credentials required for Gmail, Drive, Airtable, Twilio, Tavily, SerpAPI, WordPress, or related tools

## What must NOT go into GitHub backup
- Raw token files
- `.env` values
- API keys
- private app passwords
- credential JSON files with active secrets

## Recommended private backup path
Use a separate local-only backup location outside the GitHub repo, such as:
- `~/.openclaw/backups/private-secrets/`

That private path should itself be protected by host-level backup, snapshots, or an encrypted archive.

## Recommended procedure
1. Create the private backup directory if missing
2. Copy secret-bearing files into the private backup path
3. Preserve file permissions where practical
4. Do not print secret contents into logs or chat
5. Record only file paths and timestamps in normal documentation
6. Re-run after any credential rotation or major integration update

## Validation after private backup
- confirm expected files exist in the private backup path
- confirm no raw secrets were copied into the GitHub repo
- confirm restore documentation still points to the right paths

## Current status
Private secret backup path is documented, but not yet fully implemented as an automated scheduled backup job.
