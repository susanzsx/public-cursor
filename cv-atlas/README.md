# CV Atlas — Document forgery detection

Portable project layout for **Phase 1: data collection & understanding**. On your machine, mirror this under:

`/mnt/nas/public2/simon/projects/cv-atlas/`

## Directories

| Path | Purpose |
|------|---------|
| `data/forgery_cases/` | Bypass / templated-background attack samples (`signature_id` patterns) |
| `data/genuine_cases/` | Genuine document samples for contrast |
| `data/quality_notes.md` | Human + automated QC flags |
| `experiments/` | One subfolder per experiment + `EXPERIMENT_LOG.md` |
| `scripts/` | Download helpers, validation, organization |

## Phase 1 checklist

1. Pull document images from the eKYC pipeline (bypassed attack cases).
2. Organize into `forgery_cases` / `genuine_cases` with consistent naming.
3. Read reference: `cv-tdd-core` IDV embedding v2 (`embedding_pipeline.py`, `background_model.py`, `embedding.py`).
4. Run `scripts/validate_images.py` on each batch; append issues to `quality_notes.md`.

## GPU (later phases)

Prefer `cuda:2` or `cuda:3`; leave 0–1 for production.
