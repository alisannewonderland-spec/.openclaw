# Recovery Coverage

## Currently recoverable through GitHub backup
- Workspace instruction files and durable markdown files in the Ella workspace
- MEMORY.md and shared operating rules
- Backup scripts and verification scripts
- Durable workflow docs created in the workspace

## High-value local items not yet fully covered by the current GitHub backup path
- Session transcripts in `/home/nate/.openclaw/agents/alisanne/sessions/`
- Custom skill files in `/home/nate/.openclaw/skills/`
- Local helper scripts in `/home/nate/.openclaw/tools/`
- OpenClaw runtime/state directories outside the workspace backup scope
- Inbound media files
- Restore instructions for rebuilding the current system

## Sensitive items that must NOT be pushed into GitHub
- `.env` files
- OAuth tokens
- API keys
- credential JSON files
- private tokens and secret values

## Safe expansion plan
1. Add recoverability coverage for non-secret custom skills
2. Add recoverability coverage for non-secret helper scripts
3. Add recoverability documentation for sessions/state coverage
4. Create a private local inventory of credentials and token locations without storing raw secret values in GitHub
5. Document exact restore order

## Current priority
Expand coverage safely without leaking secrets.
