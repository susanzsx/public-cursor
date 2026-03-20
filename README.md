# public-cursor

Workspace repository for Cursor Cloud Agent API tasks.

This repo is used as a sandbox by [Vibe Track](https://github.com/simontt88/vibe-track-open) to run Cursor Cloud Agents programmatically.

## Card template reuse detection (doc-front)

This repo now includes a baseline pipeline to detect **document template reuse** using:

- face-masked `doc_front` image embedding (CLIP ViT-B/32),
- clustering (DBSCAN on cosine distance),
- report outputs (CSV + HTML preview).

### Install

```bash
python -m pip install -e .
python -m pip install pytest
```

### Run

```bash
card-template-reuse \
  --csv "/path/to/IDV Bypass_Report_20260316.csv" \
  --image-root "/path/to/images-root" \
  --out-dir "/tmp/template_reuse_report" \
  --eps 0.12 \
  --min-samples 2
```

Outputs:

- `template_clusters.csv`
- `template_clusters.html`
- `doc_front_face_masked_embeddings.npz`

### Test

```bash
pytest -q
```
