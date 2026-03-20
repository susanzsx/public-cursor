## Atlas capabilities (API surface) + what is tested

This doc is written to answer three recurring questions:

1) What Atlas can do with the “specialize API” (tools endpoints).
2) Which capabilities are actually tested (vs. only theoretically available).
3) How to restrict access so Atlas can read the whole NAS but cannot delete/modify code outside a project path.

### Capability map (by tool category)

#### Shell execution (NAS host)
- **What it enables**: run commands; run Python scripts; inspect GPUs; import reference repos; copy files into project workspace.
- **Primary risks**: write/delete/permissions escalation if not sandboxed.
- **Recommended guard**: enforce a project-root allowlist for write/delete/move/chmod/chown/redirect operations; allow read everywhere.

#### Filesystem read/write (if provided as a tool)
- **What it enables**: read files, write files, list directories, delete files.
- **Primary risks**: unintended modification/deletion outside project path.
- **Recommended guard**: server-side path canonicalization + allowlist for mutation ops; deny deletes outside root; deny writes outside root.

#### SQL / data query
- **What it enables**: run analytics queries; fetch case lists; generate training cohorts.
- **Primary risks**: exfiltration of sensitive data; expensive queries; broad scans.
- **Recommended guard**: per-table allowlist; row limits; query timeouts; auditing.

#### Historical search
- **What it enables**: retrieve prior runs, prompts, and decisions for continuity.
- **Primary risks**: leaking confidential context into outputs.
- **Recommended guard**: scope controls; redaction; access logs.

#### Deliver (email / Lark)
- **What it enables**: send operational updates, experiment results, urgent alerts.
- **Primary risks**: wrong recipients; leaking secrets; spam.
- **Recommended guard**: recipient allowlist; mandatory subject prefix; content scanning/redaction.

#### Skills management
- **What it enables**: list/create/update/merge skills; curate skill sets.
- **Primary risks**: overwriting good skills; duplicating skills; publishing private content.
- **Recommended guard**: require diff previews; publish only when explicitly intended; keep merged output synthesized and reviewed.

#### Sub-agent launching
- **What it enables**: parallel exploration/testing; delegated analysis.
- **Primary risks**: runaway cost; uncontrolled tool usage.
- **Recommended guard**: quotas; restricted tool sets; explicit prompts and stop controls.

### What I can test from this repo vs. what needs the NAS environment

This Cursor workspace repo can include **reference implementations** and **unit tests** for safety guards, but it cannot directly validate your private NAS endpoints unless those endpoints are available inside this environment.

#### Tested here (in-repo, deterministic)
- **Path guard logic**: canonicalization, symlink escape prevention, allow/deny decisions.
- **Safe delete/write wrappers**: ensure “deny outside root” is enforced.
- **Command risk heuristic** (optional): detect obvious destructive shell patterns.

#### Needs NAS tool access to test end-to-end
- “Shell tool” behavior on the NAS host (actual enforcement of read-only outside root).
- ODPS/warehouse query tool access and permissions.
- Deliver tool routing to email/Lark.
- Marketplace/skills endpoints availability.

### How to restrict Atlas to read NAS but not delete/modify outside project root

**Non-negotiable**: enforce this **server-side** (in the API/tool implementation), not only in the agent prompt.

Recommended policy:
- Define a single **project root** (e.g. `/mnt/nas/public2/simon/projects/cv-atlas`).
- Allow **read operations** on any path (subject to org policy).
- Allow **write/delete/move/chmod/chown** only when the *realpath* is under the project root.
- For shell execution, optionally enforce:
  - deny commands containing `rm`, `rmdir`, `mv`, `chmod`, `chown`, redirections like `>`, `>>`, `2>`, and here-docs **unless** every referenced path is inside root (hard to prove reliably).
  - prefer a higher-level FS tool for mutations (safer to validate).

This repo includes a minimal reference implementation in `atlas_safety/safe_fs.py` that you can copy into the tool server (or wrap around mutation endpoints).

