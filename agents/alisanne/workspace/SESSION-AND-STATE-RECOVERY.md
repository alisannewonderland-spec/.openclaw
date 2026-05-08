# Session and State Recovery

## Purpose
Clarify what parts of session history and OpenClaw runtime state are not yet fully covered by the current GitHub-backed recovery path.

## Current likely gaps
- Session transcripts in `~/.openclaw/agents/alisanne/sessions/`
- Session index files such as `sessions.json`
- Some runtime state under `~/.openclaw/workspace/state/`
- Delivery queue / failed queue items
- Some inbound media files
- Some OpenClaw logs useful for investigation but not yet mirrored into GitHub backup

## Recovery options
### Option 1: selective historical backup
Back up session transcripts and key state snapshots into a private archive path.

### Option 2: rolling local snapshot backup
Keep periodic local snapshots of the relevant OpenClaw directories outside GitHub.

### Option 3: hybrid approach
- GitHub for non-secret durable files
- private local archive for session/state recovery
- private secret backup for credentials/tokens

## Recommendation
Use the hybrid approach.

## Why not put all session/state into GitHub
- may include sensitive content
- may be noisy and large
- may contain transient runtime artifacts
- may complicate clean restore and review

## Safer next step
Create a private archive plan for:
- `~/.openclaw/agents/alisanne/sessions/`
- selected `~/.openclaw/workspace/state/`
- selected OpenClaw logs and media if needed

## Current status
Session and runtime-state recovery is documented as a separate layer, but not yet fully automated.
