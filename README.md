# public-cursor

Workspace repository for Cursor Cloud Agent API tasks.

This repo is used as a sandbox by [Vibe Track](https://github.com/simontt88/vibe-track-open) to run Cursor Cloud Agents programmatically.

## Atlas safety references (path restrictions)

- `docs/atlas_capabilities_and_tests.md`: capability map + what is tested + recommended enforcement.
- `docs/atlas_path_restrictions.md`: design notes for “read anywhere, mutate only under project root”.
- `atlas_safety/`: reference implementation (`PathGuard`, safe FS wrappers) + tests in `tests/`.
