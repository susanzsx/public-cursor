# Cursor Agent Program (reference snapshot)

This file is a **consolidated reference** for how Cursor documents its agent product. It is not an official Cursor file; it summarizes public documentation (e.g. [Agent Skills](https://cursor.com/docs/skills), [Prompting agents](https://cursor.com/docs/agent/prompting), [Agent overview](https://cursor.com/docs/agent/overview)) as of 2026-03-20.

## What Cursor calls “skills”

- **Agent Skills** are described as an **open standard** for packaging reusable knowledge and scripts.
- Typical layout: skills live under **`.cursor/skills/`** or **`.agents/skills/`** with a **`SKILL.md`** (or equivalent) per skill.
- Skills are **repo-local** unless you share them via git or another channel—there is no built-in “marketplace” in the editor the way Vibe Track provides.

## Prompting & context

- **@ mentions** to pull files, folders, or symbols into context.
- **Images** can be attached for visual tasks.
- **Model choice** can be switched per task.
- Docs emphasize **letting the agent search** the codebase rather than pasting huge context up front.

## Modes & safety (product UX)

Public docs describe multiple ways to work with the agent (names may vary by version):

- **Build / Agent** — full tool use for implementation work.
- **Plan** — outline approach and clarify before large edits.
- **Ask** — read-only exploration.
- **Debug** — focused troubleshooting flows.
- **Checkpoints** — snapshots before risky changes so the user can roll back.

## Comparison to Vibe Track / Atlas (one paragraph)

Cursor optimizes for **local, versionable artifacts** (rules files, skill folders) and **explicit user-driven modes**. Vibe Track adds **central skills**, **skill sets**, **team sharing**, **persistent memory**, and **delivery** (email/Lark). Neither side is strictly “better”; Cursor is stronger on **local open formats and rollback UX**; Vibe Track is stronger on **org-wide skill lifecycle and autonomous integrations**.

See `CURSOR_VS_VIBE_TRACK_COMPARISON.md` in this repository for a structured gap analysis and adoption ideas.
