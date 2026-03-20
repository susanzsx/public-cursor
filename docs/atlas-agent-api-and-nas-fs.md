# Atlas agent — HTTP tool API and NAS filesystem

Atlas (the Vibe Track server-side agent) uses the same authenticated **tool HTTP API** as interactive chat. This document lists what Atlas can do via that API and what was **live-tested** against the deployment.

## Required headers

Every tool request should include:

- `Authorization: Bearer <JWT>` (authenticated user / service role as configured)
- `X-Agent-Conv: <conversation uuid>` (routes the call to a session)
- `X-Active-Team: <team uuid>` (team context)
- `Content-Type: application/json` for POST bodies

Base URL is environment-specific (example: `https://vibe-track.ngrok.app`).

## Tool endpoints (capability matrix)

| Capability | HTTP | Path | Body highlights |
|------------|------|------|-----------------|
| Historical / KB search | POST | `/api/tools/search` | `query`, `scope`, `limit` |
| ODPS SQL | POST | `/api/tools/query` | `sql`, `limit` |
| Python | POST | `/api/tools/python` | `code`, `timeout` |
| Charts | POST | `/api/tools/chart` | `type`, `title`, `data` |
| Email / Lark | POST | `/api/tools/deliver` | `channel`, recipients, `html` / `content` |
| Agent memory | POST | `/api/tools/memory` | `action` (`get` / set-style ops), `key`, optional `value` |
| **NAS / local FS** | POST | `/api/tools/fs` | `action` (`read`, `list`, …), `path`, optional `limit` |
| Skills CRUD | POST | `/api/tools/skills` | `action` (`list`, `get`, `create`, …) — standalone skills may require KB linkage on create |
| Sub-agents | POST | `/api/tools/subagent` | `action` (`launch`, `poll`, `stop`) |
| Skill sets | GET / POST / PATCH | `/api/skill-sets`, `/api/skill-sets/<slug>` | Curate bundles; `POST /api/skill-sets/activate` |
| Marketplace | GET | `/api/skills/marketplace?search=` | Discover published skills |

“Only visible for Atlas” in product terms usually means **these routes are not exposed in the browser UI** for normal users, but they are still **ordinary HTTPS endpoints** gated by auth headers — not a separate private protocol.

## NAS filesystem (`/api/tools/fs`) — allowlist (verified)

Live checks (2026-03-20) against the ngrok deployment:

| Test | Path | Result |
|------|------|--------|
| List repos | `POST …/fs` `{"action":"list","path":"/mnt/nas/public2/simon/repos"}` | **200** — directory entries returned (e.g. `vibe-track-open`, `aai-pipeline`, …) |
| Read file | `{"action":"read","path":"/mnt/nas/public2/simon/repos/vibe-track-open/README.md","limit":40}` | **200** — file content returned |
| Outside allowlist | `{"action":"list","path":"/mnt/nas/public2"}` | **Error** — `Path must be under /mnt/nas/public2/simon` |
| Outside allowlist | `{"action":"list","path":"/mnt/nas"}` or `/` | Same error |

**Conclusion:** Atlas can read and list anywhere under **`/mnt/nas/public2/simon/**`**, including all Git checkouts under `repos/`. That is already **much more than a single workspace**, but it is **not the entire NAS tree** until the server expands the allowed root (see `nas-fs-whole-volume-spec.md`).

## AAI Pipeline vs Atlas tools

- **AAI Pipeline** is a separate workflow engine (YAML, scheduled jobs, ODPS/OSS nodes, reports). It does not automatically inherit Atlas’s `fs` allowlist.
- **Atlas** uses the HTTP tools above interactively or from automation that calls the same routes.
- To give pipelines “whole NAS” parity, add a workflow node or script that performs filesystem operations **either** via the same `fs` API (after allowlist change) **or** via direct mount access inside the pipeline runner — keeping security policy in one place.

## Suggested regression checks

1. `fs` + `list` on `/mnt/nas/public2/simon/repos` — must return directories.
2. `fs` + `read` on a known file under `repos/<project>/…` — must return content.
3. Negative: `list` on `/mnt/nas/public2` — expect allowlist error until backend is intentionally widened.
4. `search` — orthogonal to NAS; empty results may only mean nothing indexed, not FS failure.

---

*Authored in repo `public-cursor` branch `cursor/atlas-nas-api-access-3d67` for handoff to Vibe Track server implementation.*
