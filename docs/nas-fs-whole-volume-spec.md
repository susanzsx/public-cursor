# Spec: expand Atlas `fs` allowlist to full NAS (or configurable root)

## Problem

Today `POST /api/tools/fs` rejects paths outside:

```text
/mnt/nas/public2/simon
```

Verified error message: `Path must be under /mnt/nas/public2/simon`.

Users want **Atlas** (and optionally AAI Pipeline sidecars) to access the **whole NAS** or additional mount points without duplicating data under `simon/`.

## Goal

- Allow configurable **one or more allowed roots** (e.g. `/mnt/nas`, `/mnt/nas/public2`, team-specific prefixes).
- Preserve **path traversal safety**: resolved real path must stay under an allowed root after `realpath` / canonicalization.
- Keep **auditability**: log `action`, `path`, `user_id`, `conversation_id` for read/list/write.

## Proposed implementation (Vibe Track server)

1. **Environment / config**  
   - `NAS_FS_ALLOWED_ROOTS` — comma-separated list, default `/mnt/nas/public2/simon` for backward compatibility.  
   - Example for “whole NAS”: `/mnt/nas`  
   - Optional per-team overrides later (DB or team metadata).

2. **Validation**  
   - Normalize: resolve symlinks with `realpath` (or equivalent) and ensure `resolved.startsWith(allowedRoot + '/') || resolved === allowedRoot`.  
   - Reject `..` segments before resolution.  
   - Optional: max depth / max entries for `list`.

3. **AAI Pipeline**  
   - If pipelines should not get broader access than Atlas, call the same `fs` HTTP API with service credentials.  
   - If pipelines run on workers with direct mounts, enforce the **same** root list in pipeline worker config to avoid policy drift.

4. **Docs / product**  
   - Update agent skill “Workspace Navigation” to state the active roots.  
   - In UI, show which mount prefixes Atlas may use (admin-only).

## Rollout

1. Ship config with old default → no behavior change.  
2. Set `NAS_FS_ALLOWED_ROOTS=/mnt/nas` (or desired set) in production Atlas environment.  
3. Run regression matrix from `atlas-agent-api-and-nas-fs.md`.

---

*Design note for `vibe-track` / `vibe-track-open` backend — not applied in this sandbox repo.*
