# Restore Order

## Goal
Restore the Ella / Alisanne OpenClaw environment in the safest practical order.

## Order
1. Restore the GitHub backup repository content
2. Restore workspace markdown files into the active Ella workspace
3. Restore custom skills into `~/.openclaw/skills/`
4. Restore non-secret helper scripts into `~/.openclaw/tools/`
5. Restore session transcripts if needed for historical recovery
6. Restore private credentials/tokens from a separate non-Git backup source
7. Reconfirm cron jobs, helper wrappers in `/home/nate/bin`, and external integrations
8. Test Gmail read/send, Drive search, Airtable search, and other helpers one by one
9. Recheck backup cron and verification cron

## Important rule
Secrets should be restored from a private backup path, not from GitHub.

## Validation after restore
- Confirm workspace files are present
- Confirm skills exist
- Confirm helper scripts exist
- Confirm wrappers in `/home/nate/bin` exist
- Confirm cron entries exist
- Confirm backup and verification scripts run cleanly
- Confirm key tools are tested before calling the system live
