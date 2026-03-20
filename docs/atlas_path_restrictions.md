## Path restriction design: read anywhere, mutate only under project root

Goal: Atlas can **read the whole NAS**, but can only **write/delete** inside a configured project directory.

### Threat model
- Accidental deletion of code/data outside project root.
- Symlink traversal escape (e.g. writing into `root/link -> /etc`).
- Path tricks (`..`, redundant slashes, unicode normalization).

### Required invariants
- All mutation operations must validate:
  1) Path is absolute (or resolve relative paths against a fixed working dir).
  2) Canonical `realpath` is under the canonical project root `realpath`.
  3) Operation is allowed by action type (write/delete/move/chmod).

### Recommended server-side enforcement points

#### 1) Filesystem mutation tool (preferred)
If you have a dedicated FS tool (read/write/delete/list):
- Enforce allowlist at the API boundary.
- Keep `read` broadly permitted; guard `write/delete/move`.

#### 2) Shell tool
Shell is hard to sandbox purely by regex. Best practice is:
- Provide a **separate** FS mutation endpoint with strict path validation.
- Keep shell mainly for **read-only** introspection + execution where outputs are written under project root.

If you must gate shell:
- Run shell under a service account with filesystem permissions that match policy (OS-level enforcement).
- Optionally add a “deny list” for obviously destructive commands, but treat it as defense-in-depth only.

### Reference implementation

This repo includes:
- `atlas_safety/path_guard.py`: canonical path checks + “is under root” logic.
- `atlas_safety/safe_fs.py`: safe wrappers for write/delete/mkdir that deny outside root.

You can reuse these in your tool server implementation so the restriction is enforced even if the agent tries to bypass it.
