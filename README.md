# public-cursor

Workspace repository for Cursor Cloud Agent API tasks.

This repo is used as a sandbox by [Vibe Track](https://github.com/simontt88/vibe-track-open) to run Cursor Cloud Agents programmatically.

## atlas-heartbeat (local email renderer)

This repo includes a tiny, dependency-free Python module that **renders a professional HTML “heartbeat” email**
and “delivers” it into a local `outbox/` directory (file-based outbox).

### Run

```bash
python3 -m atlas_heartbeat.cli --agent-name Atlas --to hiu.tuan.ting@advancegroup.com
```

It prints the path to the generated HTML file (saved under `outbox/` by default).

### Test

```bash
python3 -m unittest -q
```
